"""
TensorFlow.org Mock Site - Flask Application
=============================================
A faithful simulation of tensorflow.org for browser agent training and evaluation.
"""

import os
import json
import copy
from datetime import datetime

from flask import (
    Flask, render_template, request, jsonify, abort, url_for, redirect
)
import markdown as md
from markupsafe import Markup

# ---------------------------------------------------------------------------
# App Configuration
# ---------------------------------------------------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, '..', 'data')
TEMPLATE_DIR = os.path.join(BASE_DIR, '..', 'templates')
STATIC_DIR = os.path.join(BASE_DIR, '..', 'static')

app = Flask(
    __name__,
    template_folder=TEMPLATE_DIR,
    static_folder=STATIC_DIR,
    static_url_path='/static'
)
app.config['SECRET_KEY'] = 'tf-mock-dev-key'

# ---------------------------------------------------------------------------
# Jinja2 Custom Filters
# ---------------------------------------------------------------------------


@app.template_filter('markdown')
def markdown_filter(text):
    """Convert markdown text to HTML."""
    if not text:
        return ''
    extensions = ['fenced_code', 'codehilite', 'tables', 'toc', 'attr_list']
    html = md.markdown(text, extensions=extensions)
    return Markup(html)


@app.template_filter('truncate_words')
def truncate_words_filter(text, num_words=30):
    """Truncate text to a given number of words."""
    if not text:
        return ''
    words = text.split()
    if len(words) <= num_words:
        return text
    return ' '.join(words[:num_words]) + '...'


# ---------------------------------------------------------------------------
# Data Loading
# ---------------------------------------------------------------------------

def load_json(filename):
    """Load a JSON file from the data directory. Returns empty list/dict on failure."""
    filepath = os.path.join(DATA_DIR, filename)
    if not os.path.exists(filepath):
        return []
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)


def load_all_data():
    """Load all JSON data files into a dictionary."""
    return {
        'tutorials': load_json('tutorials.json'),
        'guides': load_json('guides.json'),
        'api_modules': load_json('api_modules.json'),
        'models': load_json('models.json'),
        'blog_posts': load_json('blog_posts.json'),
        'events': load_json('events.json'),
        'install_configs': load_json('install_configs.json'),
    }


# Load data at startup
DATA = load_all_data()

# ---------------------------------------------------------------------------
# State Management
# ---------------------------------------------------------------------------

DEFAULT_STATE = {
    'search_history': [],
    'newsletter_signups': [],
    'visited_tutorials': [],
    'visited_guides': [],
    'visited_models': [],
    'visited_api_pages': [],
    'visited_blog_posts': [],
    'theme': 'light',
    'selected_version': '2.15',
}

# Global mutable state
_state = copy.deepcopy(DEFAULT_STATE)


def get_state():
    """Return the current mutable state."""
    global _state
    return _state


def reset_state():
    """Reset state to defaults."""
    global _state
    _state = copy.deepcopy(DEFAULT_STATE)


def record_visit(section, slug):
    """Record a page visit in state."""
    state = get_state()
    key = f'visited_{section}'
    if key in state and slug not in state[key]:
        state[key].append(slug)


# ---------------------------------------------------------------------------
# Helper Functions
# ---------------------------------------------------------------------------

def find_by_slug(collection, slug):
    """Find an item in a collection by its slug field."""
    if not collection:
        return None
    for item in collection:
        if item.get('slug') == slug:
            return item
    return None


def search_content(query, section_filter=None):
    """
    Search across all content types.
    Returns a list of results with title, snippet, section, and url.
    """
    if not query:
        return []

    query_lower = query.lower()
    results = []

    # Search tutorials
    if not section_filter or section_filter == 'tutorials':
        for item in DATA.get('tutorials', []):
            if _matches(item, query_lower, ['title', 'description', 'category', 'content']):
                results.append({
                    'title': item.get('title', ''),
                    'snippet': _make_snippet(item, query_lower),
                    'section': 'Tutorials',
                    'url': f"/tutorials/{item.get('slug', '')}",
                })

    # Search guides
    if not section_filter or section_filter == 'guide':
        for item in DATA.get('guides', []):
            if _matches(item, query_lower, ['title', 'description', 'topic', 'content']):
                results.append({
                    'title': item.get('title', ''),
                    'snippet': _make_snippet(item, query_lower),
                    'section': 'Guide',
                    'url': f"/guide/{item.get('slug', '')}",
                })

    # Search API modules
    if not section_filter or section_filter == 'api':
        for item in DATA.get('api_modules', []):
            if _matches(item, query_lower, ['name', 'description', 'module_path']):
                results.append({
                    'title': item.get('name', ''),
                    'snippet': _make_snippet(item, query_lower),
                    'section': 'API',
                    'url': f"/api/{item.get('module_path', '')}",
                })

    # Search models
    if not section_filter or section_filter == 'models':
        for item in DATA.get('models', []):
            if _matches(item, query_lower, ['name', 'description', 'category', 'task_type']):
                results.append({
                    'title': item.get('name', ''),
                    'snippet': _make_snippet(item, query_lower),
                    'section': 'Models',
                    'url': f"/models/{item.get('slug', '')}",
                })

    # Search blog posts
    if not section_filter or section_filter == 'community':
        for item in DATA.get('blog_posts', []):
            if _matches(item, query_lower, ['title', 'content', 'author', 'tags']):
                results.append({
                    'title': item.get('title', ''),
                    'snippet': _make_snippet(item, query_lower),
                    'section': 'Community',
                    'url': f"/community/blog/{item.get('slug', '')}",
                })

    return results


def _matches(item, query_lower, fields):
    """Check if any field in the item matches the query."""
    for field in fields:
        value = item.get(field, '')
        if isinstance(value, list):
            value = ' '.join(str(v) for v in value)
        if isinstance(value, str) and query_lower in value.lower():
            return True
    return False


def _make_snippet(item, query_lower):
    """Create a text snippet from the best matching field."""
    # Try description first, then content
    for field in ['description', 'content', 'title']:
        text = item.get(field, '')
        if not text or not isinstance(text, str):
            continue
        text_lower = text.lower()
        idx = text_lower.find(query_lower)
        if idx != -1:
            start = max(0, idx - 50)
            end = min(len(text), idx + len(query_lower) + 100)
            snippet = text[start:end]
            if start > 0:
                snippet = '...' + snippet
            if end < len(text):
                snippet = snippet + '...'
            return snippet
    # Fallback to description
    desc = item.get('description', '')
    if desc:
        return desc[:150] + ('...' if len(desc) > 150 else '')
    return ''


def get_autocomplete_suggestions(query):
    """Generate autocomplete suggestions for search."""
    if not query:
        return []

    query_lower = query.lower()
    suggestions = set()

    # Collect matching titles from all sections
    for item in DATA.get('tutorials', []):
        title = item.get('title', '')
        if query_lower in title.lower():
            suggestions.add(title)

    for item in DATA.get('guides', []):
        title = item.get('title', '')
        if query_lower in title.lower():
            suggestions.add(title)

    for item in DATA.get('api_modules', []):
        name = item.get('name', '')
        if query_lower in name.lower():
            suggestions.add(name)

    for item in DATA.get('models', []):
        name = item.get('name', '')
        if query_lower in name.lower():
            suggestions.add(name)

    for item in DATA.get('blog_posts', []):
        title = item.get('title', '')
        if query_lower in title.lower():
            suggestions.add(title)

    # Sort and limit
    sorted_suggestions = sorted(suggestions)[:10]
    return sorted_suggestions


# ---------------------------------------------------------------------------
# Context Processor - Inject common data into all templates
# ---------------------------------------------------------------------------

@app.context_processor
def inject_globals():
    """Inject global variables into all templates."""
    return {
        'current_year': datetime.now().year,
        'tf_version': get_state().get('selected_version', '2.15'),
        'theme': get_state().get('theme', 'light'),
        'nav_sections': [
            {'name': 'Install', 'url': '/install'},
            {'name': 'Tutorials', 'url': '/tutorials'},
            {'name': 'Guide', 'url': '/guide'},
            {'name': 'API', 'url': '/api'},
            {'name': 'Models', 'url': '/models'},
            {'name': 'Community', 'url': '/community'},
        ]
    }


# ---------------------------------------------------------------------------
# Error Handlers
# ---------------------------------------------------------------------------

@app.errorhandler(404)
def page_not_found(e):
    """Handle 404 errors gracefully."""
    try:
        return render_template('404.html', error=str(e)), 404
    except Exception:
        return jsonify({'error': 'Page not found', 'path': request.path}), 404


@app.errorhandler(500)
def internal_error(e):
    """Handle 500 errors."""
    try:
        return render_template('500.html', error=str(e)), 500
    except Exception:
        return jsonify({'error': 'Internal server error'}), 500


# ---------------------------------------------------------------------------
# Main Page Routes
# ---------------------------------------------------------------------------

@app.route('/')
def homepage():
    """Homepage with hero, features, quickstart code, ecosystem."""
    quickstart_code = """import tensorflow as tf

# Load a dataset
mnist = tf.keras.datasets.mnist
(x_train, y_train), (x_test, y_test) = mnist.load_data()

# Build a model
model = tf.keras.models.Sequential([
    tf.keras.layers.Flatten(input_shape=(28, 28)),
    tf.keras.layers.Dense(128, activation='relu'),
    tf.keras.layers.Dropout(0.2),
    tf.keras.layers.Dense(10)
])

# Train the model
model.compile(optimizer='adam',
              loss=tf.keras.losses.SparseCategoricalCrossentropy(from_logits=True),
              metrics=['accuracy'])
model.fit(x_train, y_train, epochs=5)"""

    features = [
        {
            'title': 'Easy model building',
            'description': 'Build and train ML models easily using intuitive high-level APIs like Keras with eager execution.',
            'icon': 'build',
        },
        {
            'title': 'Robust ML production',
            'description': 'Easily train and deploy models in the cloud, on-prem, in the browser, or on-device.',
            'icon': 'production',
        },
        {
            'title': 'Powerful experimentation',
            'description': 'A simple and flexible architecture to take new ideas from concept to code, to state-of-the-art models.',
            'icon': 'experiment',
        },
    ]

    ecosystem = [
        {'name': 'TensorFlow Lite', 'description': 'Deploy on mobile and edge devices.'},
        {'name': 'TensorFlow.js', 'description': 'Deploy in the browser and Node.js.'},
        {'name': 'TFX', 'description': 'End-to-end ML pipelines for production.'},
        {'name': 'TF Hub', 'description': 'Reusable machine learning modules.'},
    ]

    return render_template(
        'index.html',
        quickstart_code=quickstart_code,
        features=features,
        ecosystem=ecosystem,
        recent_tutorials=DATA.get('tutorials', [])[:3],
        recent_blog_posts=DATA.get('blog_posts', [])[:3],
    )


@app.route('/install')
def install_page():
    """Install page with platform/package/GPU selectors."""
    install_configs = DATA.get('install_configs', [])

    # Default selections
    platform = request.args.get('platform', 'linux')
    package = request.args.get('package', 'pip')
    gpu = request.args.get('gpu', 'false') == 'true'
    python_version = request.args.get('python', '3.9')

    # Find matching config
    selected_config = None
    for config in install_configs:
        if (config.get('platform') == platform and
                config.get('package_manager') == package):
            selected_config = config
            break

    return render_template(
        'install/index.html',
        install_configs=install_configs,
        selected_config=selected_config,
        platform=platform,
        package=package,
        gpu=gpu,
        python_version=python_version,
    )


@app.route('/tutorials')
def tutorials_listing():
    """Tutorial listing with category filter and search."""
    tutorials = DATA.get('tutorials', [])
    category = request.args.get('category', '')
    search_query = request.args.get('q', '')

    # Filter by category
    if category:
        tutorials = [t for t in tutorials if t.get('category', '').lower() == category.lower()]

    # Filter by search query
    if search_query:
        query_lower = search_query.lower()
        tutorials = [
            t for t in tutorials
            if query_lower in t.get('title', '').lower()
            or query_lower in t.get('description', '').lower()
            or query_lower in t.get('category', '').lower()
        ]

    # Get all categories for filter UI
    all_categories = sorted(set(
        t.get('category', 'General') for t in DATA.get('tutorials', [])
    ))

    return render_template(
        'tutorials/index.html',
        tutorials=tutorials,
        categories=all_categories,
        selected_category=category,
        search_query=search_query,
    )


@app.route('/tutorials/<slug>')
def tutorial_detail(slug):
    """Individual tutorial detail page."""
    tutorial = find_by_slug(DATA.get('tutorials', []), slug)
    if not tutorial:
        abort(404)

    record_visit('tutorials', slug)

    # Find related tutorials (same category)
    related = [
        t for t in DATA.get('tutorials', [])
        if t.get('category') == tutorial.get('category') and t.get('slug') != slug
    ][:3]

    return render_template(
        'tutorials/detail.html',
        tutorial=tutorial,
        related_tutorials=related,
    )


@app.route('/guide')
def guide_listing():
    """Guide listing grouped by topic."""
    guides = DATA.get('guides', [])

    # Group guides by topic
    topics = {}
    for guide in guides:
        topic = guide.get('topic', 'General')
        if topic not in topics:
            topics[topic] = []
        topics[topic].append(guide)

    return render_template(
        'guide/index.html',
        guides=guides,
        topics=topics,
    )


@app.route('/guide/<slug>')
def guide_detail(slug):
    """Individual guide detail page."""
    guide = find_by_slug(DATA.get('guides', []), slug)
    if not guide:
        abort(404)

    record_visit('guides', slug)

    # Find related guides (same topic)
    related = [
        g for g in DATA.get('guides', [])
        if g.get('topic') == guide.get('topic') and g.get('slug') != slug
    ][:3]

    return render_template(
        'guide/detail.html',
        guide=guide,
        related_guides=related,
    )


@app.route('/api')
def api_listing():
    """API module listing."""
    api_modules = DATA.get('api_modules', [])

    # Group by top-level module
    module_groups = {}
    for module in api_modules:
        path = module.get('module_path', '')
        top_level = path.split('/')[0] if '/' in path else path
        if top_level not in module_groups:
            module_groups[top_level] = []
        module_groups[top_level].append(module)

    return render_template(
        'api/index.html',
        api_modules=api_modules,
        module_groups=module_groups,
    )


@app.route('/api/<path:module_path>')
def api_detail(module_path):
    """Module detail page. Handles nested paths like tf/keras/layers."""
    api_modules = DATA.get('api_modules', [])

    # Find by module_path
    module = None
    for m in api_modules:
        if m.get('module_path') == module_path:
            module = m
            break

    if not module:
        # Try matching by slug as fallback
        module = find_by_slug(api_modules, module_path)

    if not module:
        abort(404)

    record_visit('api_pages', module_path)

    # Build breadcrumb from path
    parts = module_path.split('/')
    breadcrumbs = []
    for i, part in enumerate(parts):
        breadcrumbs.append({
            'name': part,
            'url': '/api/' + '/'.join(parts[:i + 1]),
        })

    # Find sub-modules
    sub_modules = [
        m for m in api_modules
        if m.get('module_path', '').startswith(module_path + '/')
        and m.get('module_path', '').count('/') == module_path.count('/') + 1
    ]

    return render_template(
        'api/detail.html',
        module=module,
        breadcrumbs=breadcrumbs,
        sub_modules=sub_modules,
    )


@app.route('/models')
def models_listing():
    """Model listing with category filter."""
    models = DATA.get('models', [])
    category = request.args.get('category', '')

    # Filter by category
    if category:
        models = [m for m in models if m.get('category', '').lower() == category.lower()]

    # Get all categories
    all_categories = sorted(set(
        m.get('category', 'General') for m in DATA.get('models', [])
    ))

    return render_template(
        'models/index.html',
        models=models,
        categories=all_categories,
        selected_category=category,
    )


@app.route('/models/<slug>')
def model_detail(slug):
    """Model detail page."""
    model = find_by_slug(DATA.get('models', []), slug)
    if not model:
        abort(404)

    record_visit('models', slug)

    # Related models (same category)
    related = [
        m for m in DATA.get('models', [])
        if m.get('category') == model.get('category') and m.get('slug') != slug
    ][:3]

    return render_template(
        'models/detail.html',
        model=model,
        related_models=related,
    )


@app.route('/community')
def community_hub():
    """Community hub with blog listing and events."""
    blog_posts = DATA.get('blog_posts', [])
    events = DATA.get('events', [])

    return render_template(
        'community/index.html',
        blog_posts=blog_posts,
        events=events,
    )


@app.route('/community/blog/<slug>')
def blog_detail(slug):
    """Blog post detail page."""
    post = find_by_slug(DATA.get('blog_posts', []), slug)
    if not post:
        abort(404)

    record_visit('blog_posts', slug)

    # Related posts
    related = [
        p for p in DATA.get('blog_posts', [])
        if p.get('slug') != slug
    ][:3]

    return render_template(
        'community/blog_detail.html',
        post=post,
        related_posts=related,
    )


@app.route('/search')
def search_page():
    """Search results page."""
    query = request.args.get('q', '')
    section = request.args.get('section', '')

    results = []
    if query:
        results = search_content(query, section_filter=section if section else None)
        # Record search in state
        state = get_state()
        state['search_history'].append({
            'query': query,
            'section': section,
            'results_count': len(results),
            'timestamp': datetime.now().isoformat(),
        })

    sections = ['tutorials', 'guide', 'api', 'models', 'community']

    return render_template(
        'search.html',
        query=query,
        results=results,
        section=section,
        sections=sections,
        results_count=len(results),
    )


# ---------------------------------------------------------------------------
# API Endpoints (JSON)
# ---------------------------------------------------------------------------

@app.route('/api/search-suggestions')
def search_suggestions():
    """JSON autocomplete endpoint."""
    query = request.args.get('q', '')
    suggestions = get_autocomplete_suggestions(query)
    return jsonify({'query': query, 'suggestions': suggestions})


@app.route('/api/newsletter-signup', methods=['POST'])
def newsletter_signup():
    """Newsletter signup endpoint."""
    data = request.get_json(silent=True) or {}
    email = data.get('email', '')

    if not email or '@' not in email:
        return jsonify({'success': False, 'error': 'Invalid email address'}), 400

    state = get_state()
    # Check if already signed up
    if email in state['newsletter_signups']:
        return jsonify({'success': False, 'error': 'Email already registered'}), 409

    state['newsletter_signups'].append(email)
    return jsonify({
        'success': True,
        'message': f'Successfully signed up {email} for the newsletter',
    })


# ---------------------------------------------------------------------------
# Env-Support Routes (Hidden - for testing/automation)
# ---------------------------------------------------------------------------

@app.route('/env/reset')
def env_reset():
    """Reset all state to defaults."""
    reset_state()
    return jsonify({'success': True, 'message': 'State reset to defaults'})


@app.route('/env/state')
def env_state():
    """Return current state as JSON."""
    return jsonify(get_state())


@app.route('/env/set-state', methods=['POST'])
def env_set_state():
    """Set state from JSON body."""
    global _state
    data = request.get_json(silent=True)
    if not data:
        return jsonify({'success': False, 'error': 'No JSON body provided'}), 400

    # Merge provided data into state
    for key, value in data.items():
        if key in _state:
            _state[key] = value

    return jsonify({'success': True, 'state': _state})


# ---------------------------------------------------------------------------
# Data Reload (for development)
# ---------------------------------------------------------------------------

@app.route('/env/reload-data')
def env_reload_data():
    """Reload all JSON data from disk."""
    global DATA
    DATA = load_all_data()
    return jsonify({'success': True, 'message': 'Data reloaded'})


# ---------------------------------------------------------------------------
# Main Entry Point
# ---------------------------------------------------------------------------

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)

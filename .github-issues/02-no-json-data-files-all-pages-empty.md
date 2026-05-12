### 描述

The application has no JSON data files, so even if templates were added, all pages would render with empty content — no tutorials, no guides, no API modules, no models, no blog posts, no events, and no install configurations.

### 复现步骤

1. Start the application
2. Navigate to any content page (e.g., `/tutorials`, `/guide`, `/api`, `/models`, `/community`)

### 期望行为

Each section should display a populated list of items. For example, the Tutorials page should show tutorial cards with titles, difficulty levels, categories, and descriptions — similar to the tutorials listing on tensorflow.org.

### 实际行为

The `data/` directory is completely empty. The application expects seven JSON files (`tutorials.json`, `guides.json`, `api_modules.json`, `models.json`, `blog_posts.json`, `events.json`, `install_configs.json`) but none of them exist. The `load_json()` function silently returns empty lists, so all pages would show "no results" or empty layouts.

### 补充信息

The FEATURE_INVENTORY claims all major content sections are implemented, but without any data files, these features cannot function.

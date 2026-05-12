### 描述

The application crashes immediately when any page is accessed because no HTML template files exist. The `templates/` directory contains empty subdirectories but zero `.html` files.

### 复现步骤

1. Install dependencies with `pip install -r requirements.txt`
2. Run `python site_sim/app.py`
3. Open `http://localhost:5000/` in a browser

### 期望行为

The homepage should load and display a TensorFlow-branded hero section, feature cards, a quickstart code snippet, and an ecosystem overview — similar to the real tensorflow.org homepage.

### 实际行为

The server returns a 500 Internal Server Error with a `jinja2.exceptions.TemplateNotFound: index.html` traceback. Every route in the application fails the same way because none of the referenced templates exist (`index.html`, `install/index.html`, `tutorials/index.html`, `tutorials/detail.html`, `guide/index.html`, `guide/detail.html`, `api/index.html`, `api/detail.html`, `models/index.html`, `models/detail.html`, `community/index.html`, `community/blog_detail.html`, `search.html`, `404.html`, `500.html`).

### 补充信息

The `templates/` directory has the correct subfolder structure (`tutorials/`, `guide/`, `api/`, `models/`, `install/`, `community/`) but all folders are empty.

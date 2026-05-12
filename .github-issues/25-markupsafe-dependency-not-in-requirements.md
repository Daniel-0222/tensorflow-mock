### 描述

The `markupsafe` package is imported in `app.py` but not listed in `requirements.txt`, which would cause an `ImportError` on a fresh install.

### 复现步骤

1. Create a fresh virtual environment
2. Run `pip install -r requirements.txt`
3. Run `python site_sim/app.py`

### 期望行为

The application should start successfully after installing all dependencies listed in `requirements.txt`.

### 实际行为

The application imports `from markupsafe import Markup` but `requirements.txt` only lists `flask`, `markdown`, and `pygments`. While `markupsafe` is typically installed as a transitive dependency of Flask, it is not explicitly listed. In some environments or with version conflicts, this could cause the import to fail. The dependency should be explicitly declared.

### 补充信息

Current `requirements.txt` contents:
```
flask
markdown
pygments
```

### 描述

The API route for search suggestions (`/api/search-suggestions`) conflicts with the API reference detail route (`/api/<path:module_path>`). A request to `/api/search-suggestions` could be captured by the API detail route and return a 404 instead of the intended JSON response.

### 复现步骤

1. Start the application
2. Send a GET request to `/api/search-suggestions?q=keras`
3. Observe whether the response is JSON autocomplete data or an API module 404 error

### 期望行为

The `/api/search-suggestions` endpoint should always return a JSON response with matching autocomplete suggestions.

### 实际行为

Flask's routing may match `/api/search-suggestions` against the `api_detail` route (`/api/<path:module_path>`) with `module_path="search-suggestions"`, which would fail to find a matching API module and return a 404 error page instead of the intended JSON. The behavior depends on route registration order, making it unreliable.

### 描述

The 404 error page template is missing, so when a user navigates to a non-existent page, they see either a raw JSON error response or a generic Flask error instead of a friendly error page.

### 复现步骤

1. Start the application
2. Navigate to a non-existent URL, e.g., `/this-page-does-not-exist`

### 期望行为

A styled 404 page should appear with the site's navigation header, a clear "Page not found" message, and links to help the user navigate back to useful content — similar to how tensorflow.org handles missing pages.

### 实际行为

The error handler tries to render `404.html`, which doesn't exist. The fallback returns a bare JSON response `{"error": "Page not found", "path": "/this-page-does-not-exist"}` with no styling or navigation, which is confusing for users.

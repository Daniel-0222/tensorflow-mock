### 描述

The search autocomplete backend endpoint exists (`/api/search-suggestions`) but there is no frontend implementation that calls it, so users never see suggestions as they type in the search bar.

### 复现步骤

1. Navigate to any page with the search bar in the header
2. Start typing a search query (e.g., "keras")
3. Look for a dropdown of autocomplete suggestions below the search field

### 期望行为

As the user types, a dropdown should appear below the search field showing matching titles from tutorials, guides, API modules, models, and blog posts — similar to the search autocomplete on tensorflow.org.

### 实际行为

No autocomplete dropdown appears. The backend endpoint `/api/search-suggestions?q=...` returns correct JSON data, but there is no JavaScript to fetch these suggestions and render them in a dropdown UI.

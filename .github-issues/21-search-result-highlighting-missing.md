### 描述

The feature inventory claims "Result highlighting" is implemented for search, but no mechanism exists to highlight the matching query terms within search result snippets.

### 复现步骤

1. Navigate to `/search?q=keras`
2. View the search results
3. Look for the search term "keras" to be highlighted (bolded, colored, or otherwise visually distinct) within the result snippets

### 期望行为

On tensorflow.org, when you search for a term, the matching text within search result snippets is visually highlighted (usually bolded or marked with a different background color) to help users quickly identify relevant matches.

### 实际行为

The `_make_snippet()` function in the backend extracts text around the match position but does not wrap the matched term in any highlight markup (e.g., `<mark>` or `<strong>` tags). The raw snippet text is returned without any emphasis on the query terms.

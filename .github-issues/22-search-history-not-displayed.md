### 描述

The application stores search history in state but provides no way for users to view their recent searches or clear their search history.

### 复现步骤

1. Perform several searches using the search page
2. Look for a "Recent searches" section or history dropdown in the search UI
3. Try to view or clear your search history

### 期望行为

The search bar could show recent search terms as suggestions, or the search page could display a "Recent searches" section — allowing users to quickly re-run previous queries.

### 实际行为

Search history is recorded in the backend state (`search_history` list with query, section, results count, and timestamp), but this data is never exposed to the user. No template or endpoint renders the search history for user consumption.

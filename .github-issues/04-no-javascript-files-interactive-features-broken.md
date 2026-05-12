### 描述

No JavaScript files exist, so all interactive features listed in the FEATURE_INVENTORY are non-functional: code copy buttons, search autocomplete, theme toggle, version selector, collapsible sidebar, tab switching, toast notifications, scroll-to-top, and mobile hamburger menu.

### 复现步骤

1. Start the application
2. Try to use any interactive feature:
   - Click a code copy button
   - Type in the search bar to see autocomplete suggestions
   - Toggle dark/light theme
   - Switch versions in the version selector
   - Collapse/expand sidebar sections
   - Click the mobile hamburger menu on a narrow viewport

### 期望行为

All interactive features should work as described in the FEATURE_INVENTORY:
- Code copy buttons should copy code snippets to the clipboard
- Search autocomplete should show suggestions as you type (the backend endpoint `/api/search-suggestions` exists)
- Theme toggle should switch between dark and light modes
- The mobile hamburger menu should open/close a navigation drawer

### 实际行为

The `static/js/` directory exists but contains no files. None of the interactive features can function without client-side JavaScript.

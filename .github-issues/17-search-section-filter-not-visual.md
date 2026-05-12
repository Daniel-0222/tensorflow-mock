### 描述

The search results page has section filter buttons (tutorials, guide, api, models, community) but the filter values use inconsistent naming with the backend logic, and the filter UI has no visual indication of which section is currently selected.

### 复现步骤

1. Navigate to `/search?q=keras`
2. Click one of the section filter buttons to narrow results
3. Observe whether the selected filter is visually highlighted

### 期望行为

On tensorflow.org, the search results page shows filter tabs/chips for different sections. The currently selected filter is visually distinct (highlighted or underlined), and clicking a filter narrows the results to that section.

### 实际行为

The search route passes a flat list of section names (`['tutorials', 'guide', 'api', 'models', 'community']`) to the template. Without a template or JavaScript, there is no way to render clickable filter buttons, indicate the active filter, or re-trigger the search when a filter is selected.

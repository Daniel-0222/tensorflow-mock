### 描述

The feature inventory claims breadcrumb navigation is implemented for inner pages, but there is no breadcrumb component in the templates. Only the API detail route generates breadcrumb data; other sections (tutorials, guides, models) do not.

### 复现步骤

1. Navigate to a tutorial detail page (e.g., `/tutorials/some-tutorial`)
2. Look for a breadcrumb trail at the top of the page (e.g., "Home > Tutorials > Tutorial Name")
3. Navigate to a guide detail page and look for the same

### 期望行为

On tensorflow.org, inner pages display breadcrumb navigation showing the user's location in the site hierarchy (e.g., "TensorFlow > Tutorials > Beginner > Basic Classification"). This aids navigation and orientation.

### 实际行为

Only the `api_detail` route generates breadcrumb data from the module path. The tutorial detail, guide detail, model detail, and blog detail routes do not generate or pass breadcrumb data to their templates. And since no templates exist, breadcrumbs cannot be displayed anywhere.

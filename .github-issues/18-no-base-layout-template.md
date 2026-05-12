### 描述

The application has no base/layout template that other templates can extend. Without a shared layout, there would be no consistent navigation bar, footer, or page structure across different pages.

### 复现步骤

1. Navigate between different sections (homepage, tutorials, guide, API, models, community)
2. Observe whether the navigation bar, footer, and overall page layout are consistent

### 期望行为

On tensorflow.org, every page shares a consistent layout: a top navigation bar with the TensorFlow logo, section links, search bar, version selector, and theme toggle; and a footer with links to resources, policies, and social media. The mock site should have a base template that all page templates extend.

### 实际行为

No base template or layout template exists. Each page template (when created) would need to independently duplicate the header, navigation, and footer markup — or a `base.html` template needs to be created for template inheritance.

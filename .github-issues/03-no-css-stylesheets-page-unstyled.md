### 描述

No CSS stylesheet files exist, so the site has no visual styling. The pages would appear as unstyled HTML with default browser rendering.

### 复现步骤

1. Start the application
2. Open any page in a browser
3. Observe that no styles are applied

### 期望行为

The site should have a polished design matching TensorFlow's visual identity: orange (#FF6F00) branding, Material Design-influenced components, card-based layouts, responsive design, a proper navigation bar, and a clean white background with dark text.

### 实际行为

The `static/css/` directory exists but contains no files. There are no stylesheets for layout, typography, navigation, cards, code blocks, dark/light theme, responsive breakpoints, or any other visual element.

### 补充信息

The original tensorflow.org uses a sophisticated design system. The mock site needs at minimum a base stylesheet covering the navigation bar, page layout, card components, code block styling, and responsive breakpoints.

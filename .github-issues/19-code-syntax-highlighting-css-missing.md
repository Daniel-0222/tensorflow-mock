### 描述

The application has no syntax highlighting CSS for code blocks. The backend uses the `codehilite` Markdown extension (powered by Pygments) to generate highlighted code, but without a Pygments CSS theme file, code blocks render as plain unstyled text.

### 复现步骤

1. Navigate to a tutorial or guide detail page that contains code examples
2. Look at the code blocks on the page

### 期望行为

Code blocks should have syntax highlighting with different colors for keywords, strings, comments, function names, etc. — similar to how tensorflow.org renders code snippets with clear syntax coloring.

### 实际行为

The Markdown filter applies the `codehilite` extension, which wraps code tokens in `<span>` elements with CSS classes (e.g., `.highlight .k`, `.highlight .s`). However, no Pygments CSS theme file exists in `static/css/`, so all code tokens render in the same default color with no visual distinction.

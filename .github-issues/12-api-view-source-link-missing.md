### 描述

The "View source" link for API reference pages, which should link to the corresponding source code on GitHub, is listed as implemented in the feature inventory but has no actual implementation.

### 复现步骤

1. Navigate to an API detail page (e.g., `/api/tf/keras`)
2. Look for a "View source on GitHub" link

### 期望行为

On tensorflow.org, each API reference page includes a "View source on GitHub" link that opens the relevant source file in the TensorFlow GitHub repository. The mock site should include a similar link.

### 实际行为

No "View source" link is present. The API module data structure (loaded from JSON) doesn't include a `source_url` or `github_url` field, and the route handler doesn't generate or pass such a link to the template.

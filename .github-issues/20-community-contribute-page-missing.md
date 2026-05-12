### 描述

The community section has no "Contribute" guidelines page. The route and data support blog posts and events, but there is no route or content for a contribution guide.

### 复现步骤

1. Navigate to `/community`
2. Look for a "Contribute" or "How to Contribute" link or section

### 期望行为

On tensorflow.org, the community section includes contribution guidelines explaining how to contribute to TensorFlow (reporting bugs, submitting PRs, documentation, etc.). The feature inventory lists "Contribute guidelines" as implemented.

### 实际行为

The `/community` route only renders blog posts and events. There is no `/community/contribute` route, no contribute template, and no contribution guidelines data. The feature inventory marks this as complete, but it is absent from the implementation.

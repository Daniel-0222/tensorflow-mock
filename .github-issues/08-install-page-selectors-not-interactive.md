### 描述

The Install page's platform/package/GPU/Python version selectors only work via URL query parameters. There are no interactive controls that let users click tabs or toggle options and see the install command update dynamically.

### 复现步骤

1. Navigate to `/install`
2. Try to select a different platform (macOS, Windows) by clicking a tab or button
3. Try to toggle the GPU/CPU option
4. Try to change the Python version

### 期望行为

On tensorflow.org's install page, users can click platform tabs (Linux, macOS, Windows), select a package manager (pip, conda, Docker), toggle GPU support, and choose a Python version. The install command updates in real time without a full page reload.

### 实际行为

The install page reads selections from URL query parameters (`?platform=linux&package=pip&gpu=false&python=3.9`). Without JavaScript and template files, there are no clickable tabs or toggles. Users would need to manually edit the URL to change selections.

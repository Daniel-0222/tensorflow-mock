### 描述

There is no way to switch between TensorFlow versions from the user interface. The backend stores a `selected_version` value but provides no endpoint to change it.

### 复现步骤

1. Start the application
2. Look for a version selector dropdown in the navigation bar
3. Try to change the TensorFlow version (e.g., from 2.15 to 2.14 or nightly)

### 期望行为

On tensorflow.org, a version selector dropdown in the header allows switching between TensorFlow versions (e.g., 2.x, nightly). Selecting a different version should update the documentation context throughout the site.

### 实际行为

No version selector UI control exists. The state defaults to `selected_version: '2.15'` but there is no route or form to update it. The version value is injected into templates via the context processor but cannot be changed by a user.

### 描述

There is no way to toggle between dark and light themes from the user interface. The backend tracks a `theme` state variable but there is no endpoint or UI control to change it.

### 复现步骤

1. Start the application
2. Look for a theme toggle button/switch in the navigation bar
3. Try to switch to dark mode

### 期望行为

On tensorflow.org, there is a theme toggle control in the header that allows switching between light and dark modes. The mock site should provide the same toggle, and the page should re-render with a dark color scheme when activated.

### 实际行为

No theme toggle UI element exists. The application state stores `theme: 'light'` as the default but provides no route or mechanism for a user to change this value. The only way to modify it is through the hidden `/env/set-state` testing endpoint.

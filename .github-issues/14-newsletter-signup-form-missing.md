### 描述

The newsletter signup endpoint exists on the backend (`/api/newsletter-signup`) but there is no signup form anywhere in the user interface.

### 复现步骤

1. Navigate to the homepage or any page
2. Scroll to the footer or look for a newsletter signup section
3. Try to find an email input field and subscribe button

### 期望行为

A newsletter signup form should be visible (typically in the footer or a dedicated section), allowing users to enter their email address and subscribe.

### 实际行为

No newsletter signup form is rendered anywhere. The POST endpoint at `/api/newsletter-signup` correctly accepts an email, validates it, and stores it in state — but no page includes a form or JavaScript that sends a request to this endpoint.

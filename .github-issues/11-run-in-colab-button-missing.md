### 描述

The "Run in Colab" button mentioned in the feature inventory for tutorial detail pages has no implementation. There is no link or button that opens a tutorial in Google Colab.

### 复现步骤

1. Navigate to a tutorial detail page (e.g., `/tutorials/some-tutorial`)
2. Look for a "Run in Google Colab" button at the top of the tutorial

### 期望行为

On tensorflow.org, each tutorial page has a prominent "Run in Google Colab" button near the top that opens the tutorial as an interactive notebook in Google Colab. The mock site should replicate this button with a link to a Colab URL.

### 实际行为

No "Run in Colab" button exists in the application. The tutorial detail route passes tutorial data to a template, but neither the template nor the tutorial data structure includes a Colab URL or a mechanism to generate one.

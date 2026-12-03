# OpenAI-compatible
AI inference

THIS WEBSITE USES COOKIES
We want you to have the best possible user experience on our website. We use cookies to analyze how visitors like you use our website, so we can make improvements. And we use cookies to make sure that the website functions normally. For more info, see our privacy policy. You can edit your cookie settings there at any time.
Allow all cookies
Allow necessary cookies
Ask AI
AI
Dedicated
Cloud
Storage
Managed
Services
Resources
We noticed you're browsing from a different part of the world.
Switch to settings tailored to your location?
yes
no
Hetzner Inference API
OpenAI-compatible
AI inference
Keep full control with the Hetzner Inference API. Use the latest open-weight models at transparent prices with zero data retention.
Get started with AI inference
Read the docs
Four reasons to choose Hetzner
Efficient models
Open weight
Fair prices
To the price calculator
For developers
OpenAI-compatible
Ready to go
With our tutorials
AI inference on your terms
You decide what your AI project will look like and how much it will cost. Choose the right plan and pay only for what you actually use—with no subscription fees or hidden costs. Your data stays in the EU and is neither stored nor shared.
Zero data retention

We do not store chat histories or generated output. None of this is used for training purposes.

Hosted in Europe

Without exception, the models run in our own data centers: GDPR-compliant and ISO 27001-certified.

Cost control

You can see how much your usage costs at any time, and you can set your own upper limit using usage limits.

Prompt caching

Here's where you can save money: For recurring prompts, we charge a much lower rate for your input tokens.

Open-weight models

Whether you're looking for an all-rounder or a specialized model, you'll find the right fit here. Openly available, no lock-in.

Ready to go

Create an API token in the Hetzner Console, select a model, and get started right away.

Model
Task
Input
Output
Actions
GLM 5.3 Flash
Chat, code, vision
/mio. tokens
/mio. tokens cached
/mio. tokens
Create API-token
: GLM 5.3 Flash
Details
: GLM 5.3 Flash
GLM 5.3
Chat, code
/mio. tokens
/mio. tokens cached
/mio. tokens
Create API-token
: GLM 5.3
Details
: GLM 5.3
Kolibri 1
Chat, code
/mio. tokens
/mio. tokens cached
/mio. tokens
Create API-token
: Kolibri 1
Details
: Kolibri 1
BGE M3
Embedding
/mio. tokens
free
Create API-token
: BGE M3
Details
: BGE M3
100% renewable grid electricity
Waterless cooling
Hosted in Europe
Easy to migrate thanks to
the OpenAI-compatible API
In just three steps, you can migrate existing applications and workflows to the Hetzner Inference API.
1

Set base URL

Replace the current base URL with Hetzner's API endpoint.
2

Add API Key

Create an API token and store it as an API key in your application.
3

Run your app

Select an available model and get started with the Hetzner Inference API.
Python
Curl
from openai import OpenAI

client = OpenAI(
    base_url="https://inference.hetzner.com/v1",
    api_key="<YOUR_INFERENCE_TOKEN>",
)

r = client.chat.completions.create(
    model="zai-org/GLM-5.3-Flash",
    messages=[{
Change the base URL 
To the API docs 
Getting started made easy
The Hetzner Inference API can be integrated into many different applications and workflows. In the first tutorial, we’ll show you how to set it up in just a few steps. Afterward, you’ll see how you can use the Hetzner Inference API with OpenCode for AI-powered programming, with n8n for workflow automation, and with Open WebUI as a chat interface.
Getting started
Open Code
Open Web UI
n8n
How an experiment turned into a finished product
Here you can read about how it all began. The Hetzner Inference API started as an experiment in which we provided our customers with a free prototype so we could gain and share experiences together. You can read about the lessons we learned from this in the blog post.
To the blog article 

Whether for personal projects or business: Many of you have been asking for an inference API. That’s what your feedback on our experiment showed us.

This is what we were looking for a long time. Processing our sensitive data in Europe, without influence of American or Chinese companies.
JENS GRÜNWALD
, AI ENGINEER AT CHURCHTOOLS INNOVATIONS GMBH
Frequently asked questions

Which model is right for my task?

Is the API compatible with OpenAI and Anthropic?

Is there a free trial?

What are the limits?

Do you store my prompts or use them for training?

THE PERFECT ADDITION TO
YOUR HETZNER INFERENCE API
GPU Servers
Explore the GPU-Line
Object Storage
Explore Object Storage
General Purpose
Explore cloud servers
Subscribe to our Newsletter
Hetzner
Company
Our Customers
Sustainability
new
Blog
Career
Pressroom
Support
Support Center
Contact
Downloads
Hetzner Docs
Status
Legal
Legal notice
Data privacy
System policies
Terms and conditions
Digital Services Act
Abuse form
© 2026 Hetzner Online GmbH. All Rights Reserved. Prices

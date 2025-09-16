# WordPress Integration Instructions

## Quiz is Now Live!
Your TestSelector quiz is deployed and accessible at: **http://18.136.193.4/static/index.html**

## Adding Quiz to WordPress Page

### Method 1: Using Elementor (Recommended)

1. **Create a New Page**
   - Go to WordPress Admin → Pages → Add New
   - Give it a title like "Find Your English Test" or "Test Selector Quiz"
   - Click "Edit with Elementor"

2. **Add HTML Widget**
   - In Elementor, search for "HTML" widget in the left panel
   - Drag the HTML widget to your page

3. **Paste the Embed Code**
   - Copy the code from `wordpress-integration.html`
   - Paste it into the HTML widget
   - The code embeds the quiz using an iframe

4. **Customize the Page**
   - Add any additional content above/below the quiz
   - Adjust the iframe height if needed (default is 800px)
   - Style the page using Elementor's design options

5. **Publish**
   - Click "Publish" to make the page live
   - Get the page URL to share

### Method 2: Using WordPress Editor

1. **Create New Page**
   - Go to Pages → Add New
   - Switch to "Code Editor" or "HTML" mode

2. **Add the HTML**
   - Paste the content from `wordpress-integration.html`
   - Switch back to Visual Editor to preview

3. **Publish the Page**

## The Embed Code

```html
<div style="width: 100%; max-width: 1200px; margin: 0 auto;">
    <h1 style="text-align: center; margin-bottom: 20px;">Find Your Perfect English Test</h1>
    <p style="text-align: center; margin-bottom: 30px;">
        Answer a few quick questions to get personalized recommendations for your study abroad journey.
    </p>
    
    <!-- Quiz iframe -->
    <iframe 
        src="http://18.136.193.4/static/index.html" 
        width="100%" 
        height="800" 
        frameborder="0"
        style="border: none; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1);">
    </iframe>
</div>
```

## Zoho Forms Integration (Next Step)

When you're ready to add Zoho Forms for lead capture:

1. **Create a Zoho Form**
   - Design a simple form with Name, Email, Phone fields
   - Configure to sync with your Zoho CRM

2. **Get the Embed Code**
   - In Zoho Forms, get the iframe embed code
   - Replace the quiz's built-in contact form

3. **Update the Integration**
   - We'll modify the quiz to redirect to Zoho Forms after quiz completion
   - Or show Zoho Forms in a modal popup before results

## Testing the Quiz

1. **Visit the quiz directly**: http://18.136.193.4/static/index.html
2. **Test the full flow**:
   - Answer all quiz questions
   - Check if recommendations appear
   - Verify the contact form (currently saves to local database)

## Important Notes

- The quiz is currently using HTTP (not HTTPS)
- When you get the actual domain (testselector.com), we'll:
  - Set up SSL certificate
  - Update the iframe URL
  - Configure proper domain pointing

## Current Infrastructure

- **Server**: AWS EC2 t3a.nano (Singapore region)
- **IP Address**: 18.136.193.4
- **Backend**: FastAPI with SQLite database
- **Frontend**: Static HTML/JS served via nginx
- **Monthly Cost**: ~$3-4

## Next Steps

1. ✅ Quiz deployed to AWS EC2
2. ✅ Accessible via public IP
3. 🔄 Add to WordPress page via Elementor
4. ⏳ Configure Zoho Forms integration
5. ⏳ Purchase and configure testselector.com domain
6. ⏳ Set up SSL certificate
7. ⏳ Add Galvanize course recommendations
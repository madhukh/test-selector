# WordPress Integration Guide

## Complete Setup Instructions for TestSelector Quiz

### Step 1: Build the Quiz

```bash
cd quiz-frontend
npm install
npm run build
```

This creates:
- `dist/quiz-app.js` (~15KB gzipped)
- `dist/quiz-app.css` (~20KB gzipped)

### Step 2: Upload to CDN

Upload both files to your CDN (Cloudflare, AWS S3, etc.):

```
https://cdn.testselector.com/quiz-app.js
https://cdn.testselector.com/quiz-app.css
```

### Step 3: Add to WordPress Page

Create or edit your quiz page (e.g., `testselector.com/quiz`)

#### Option A: Using Gutenberg HTML Block

1. Add an **HTML Block** to your page
2. Paste this code:

```html
<!-- Quiz Container -->
<div id="testselector-quiz-root"></div>

<!-- Load React from CDN -->
<script crossorigin src="https://unpkg.com/react@18/umd/react.production.min.js"></script>
<script crossorigin src="https://unpkg.com/react-dom@18/umd/react-dom.production.min.js"></script>

<!-- Load Quiz Styles -->
<link rel="stylesheet" href="https://cdn.testselector.com/quiz-app.css">

<!-- Load Quiz App -->
<script src="https://cdn.testselector.com/quiz-app.js"></script>
```

#### Option B: Using Theme Functions (More Advanced)

Add to your theme's `functions.php`:

```php
function enqueue_testselector_quiz() {
    if (is_page('quiz')) { // Only on quiz page
        // React from CDN
        wp_enqueue_script('react', 'https://unpkg.com/react@18/umd/react.production.min.js', array(), null, true);
        wp_enqueue_script('react-dom', 'https://unpkg.com/react-dom@18/umd/react-dom.production.min.js', array('react'), null, true);

        // Quiz assets
        wp_enqueue_style('testselector-quiz-css', 'https://cdn.testselector.com/quiz-app.css');
        wp_enqueue_script('testselector-quiz', 'https://cdn.testselector.com/quiz-app.js', array('react', 'react-dom'), '1.0.0', true);
    }
}
add_action('wp_enqueue_scripts', 'enqueue_testselector_quiz');
```

Then in your page content, just add:

```html
<div id="testselector-quiz-root"></div>
```

### Step 4: Test the Integration

1. Visit your quiz page: `https://testselector.com/quiz`
2. Check browser console for errors
3. Verify quiz loads and displays first question
4. Complete a full quiz flow to test all endpoints

## Troubleshooting

### Quiz doesn't load

**Check:**
1. Browser console for errors
2. React scripts load before quiz-app.js
3. `testselector-quiz-root` div exists
4. CDN URLs are accessible

**Fix:**
```javascript
// Open browser console and check:
console.log(window.React); // Should show React object
console.log(window.ReactDOM); // Should show ReactDOM object
console.log(document.getElementById('testselector-quiz-root')); // Should show div
```

### API connection errors

**Check:**
1. Backend API is running
2. CORS is enabled on backend
3. API URL is correct in build

**Fix:**
Update `.env.production` and rebuild:
```bash
VITE_API_URL=https://quiz.testselector.com/api/v1/quiz
npm run build
```

### Styling conflicts with WordPress theme

**Check:**
1. Theme CSS overriding quiz styles
2. Tailwind classes not loading

**Fix:**
Add to quiz-app.css (manually):
```css
#testselector-quiz-root * {
    all: revert;
}
```

### Phone validation errors

**Check:**
1. Phone format is E.164 (+12025551234)
2. Backend validation is working

**Test:**
```bash
curl -X POST 'http://localhost:8000/api/v1/quiz/capture-lead' \
  -H 'Content-Type: application/json' \
  -d '{"session_id":"test","name":"Test","email":"test@test.com","phone":"+12025551234"}'
```

## Performance Optimization

### Enable CDN Caching

Set cache headers for your CDN:

```
Cache-Control: public, max-age=31536000, immutable
```

### Use versioning

Add version query strings when updating:

```html
<link rel="stylesheet" href="https://cdn.testselector.com/quiz-app.css?v=1.0.1">
<script src="https://cdn.testselector.com/quiz-app.js?v=1.0.1"></script>
```

### Preload React

Add to `<head>` for faster loading:

```html
<link rel="preload" href="https://unpkg.com/react@18/umd/react.production.min.js" as="script">
<link rel="preload" href="https://unpkg.com/react-dom@18/umd/react-dom.production.min.js" as="script">
```

## Mobile Testing

Test on these screen sizes:
- 📱 Mobile: 375px (iPhone)
- 📱 Mobile: 414px (Android)
- 📱 Tablet: 768px (iPad)
- 💻 Desktop: 1440px

All quiz components are responsive and tested on these breakpoints.

## Security Checklist

- [ ] Backend API uses HTTPS
- [ ] CORS configured correctly
- [ ] E.164 phone validation enabled
- [ ] Email validation enabled
- [ ] No sensitive data in frontend bundle
- [ ] CSP headers configured
- [ ] Rate limiting on backend

## Support

If you encounter issues:

1. Check browser console (F12)
2. Check network tab for failed requests
3. Test API endpoints directly with curl
4. Verify CDN files are accessible
5. Check WordPress theme compatibility

## Updates

To update the quiz:

1. Make changes to React components
2. Rebuild: `npm run build`
3. Upload new files to CDN (with version bump)
4. Update version in WordPress integration
5. Clear CDN cache if needed

## Example: Complete WordPress Page Setup

```html
<!DOCTYPE html>
<html>
<head>
    <title>Find Your Perfect English Test | TestSelector</title>
    <meta name="description" content="Get personalized English test recommendations">

    <!-- Preload React for performance -->
    <link rel="preload" href="https://unpkg.com/react@18/umd/react.production.min.js" as="script">
    <link rel="preload" href="https://unpkg.com/react-dom@18/umd/react-dom.production.min.js" as="script">
</head>
<body>
    <!-- WordPress Header -->
    <?php get_header(); ?>

    <!-- Page Content -->
    <div class="container">
        <h1>Find Your Perfect English Test</h1>
        <p>Answer 12 quick questions to get personalized recommendations</p>

        <!-- Quiz Container -->
        <div id="testselector-quiz-root"></div>
    </div>

    <!-- WordPress Footer -->
    <?php get_footer(); ?>

    <!-- Load React from CDN -->
    <script crossorigin src="https://unpkg.com/react@18/umd/react.production.min.js"></script>
    <script crossorigin src="https://unpkg.com/react-dom@18/umd/react-dom.production.min.js"></script>

    <!-- Load Quiz -->
    <link rel="stylesheet" href="https://cdn.testselector.com/quiz-app.css?v=1.0.0">
    <script src="https://cdn.testselector.com/quiz-app.js?v=1.0.0"></script>
</body>
</html>
```

That's it! The quiz should now be fully integrated into your WordPress site.

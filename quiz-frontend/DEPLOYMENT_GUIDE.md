# Quiz Deployment Guide - CDN Upload

## ✅ Pre-Deployment Checklist

### Build Files Ready
- ✅ `quiz-app.js` - 29.35 kB (9.45 kB gzipped)
- ✅ `quiz-app.css` - 20.52 kB (4.01 kB gzipped)
- ✅ Total bundle size: 49.87 kB (under 50KB target)

### File Checksums (for verification)
```
MD5 (quiz-app.css) = 92d5ebf5614a8dfbaf05cddde7d2ee62
MD5 (quiz-app.js) = 92434ebb55c788dc54029bbf55530c45
```

### API Configuration
- Production API URL: `https://quiz.testselector.com/api/v1/quiz`
- Configured in: `.env.production`
- Status: ✅ Configured correctly

---

## Step 1: Upload to CDN

### Option A: CloudFlare Pages/R2 (Recommended)

1. **Login to CloudFlare Dashboard**
   - Navigate to R2 Storage or Pages
   - Create bucket: `testselector-quiz`

2. **Upload Files**
   ```bash
   # From quiz-frontend directory
   cd dist/

   # Upload via CloudFlare CLI (if installed)
   wrangler r2 object put testselector-quiz/quiz-app.js --file=quiz-app.js
   wrangler r2 object put testselector-quiz/quiz-app.css --file=quiz-app.css
   ```

3. **Configure Public Access**
   - Enable public access for the bucket
   - Set custom domain: `cdn.testselector.com`
   - Add CNAME: `cdn.testselector.com` → `<bucket-url>.r2.cloudflarestorage.com`

4. **Set Cache Headers**
   ```
   Cache-Control: public, max-age=31536000, immutable
   Content-Type: application/javascript (for .js)
   Content-Type: text/css (for .css)
   ```

### Option B: AWS S3 + CloudFront

1. **Create S3 Bucket**
   ```bash
   aws s3 mb s3://testselector-quiz-cdn
   ```

2. **Upload Files with Public Read**
   ```bash
   cd dist/

   aws s3 cp quiz-app.js s3://testselector-quiz-cdn/quiz-app.js \
     --acl public-read \
     --cache-control "public, max-age=31536000, immutable" \
     --content-type "application/javascript"

   aws s3 cp quiz-app.css s3://testselector-quiz-cdn/quiz-app.css \
     --acl public-read \
     --cache-control "public, max-age=31536000, immutable" \
     --content-type "text/css"
   ```

3. **Setup CloudFront Distribution**
   - Origin: S3 bucket
   - Custom domain: `cdn.testselector.com`
   - Enable gzip compression
   - HTTPS only

### Option C: Manual Upload via Web Interface

1. **Access CDN Provider Dashboard**
   - CloudFlare, AWS, or your hosting provider

2. **Create Directory Structure**
   ```
   cdn.testselector.com/
   ├── quiz-app.js
   └── quiz-app.css
   ```

3. **Upload Files**
   - Upload from: `quiz-frontend/dist/`
   - Set permissions: Public read
   - Set cache headers: 1 year (31536000 seconds)

---

## Step 2: Verify CDN URLs

After uploading, test that files are accessible:

```bash
# Test CSS file
curl -I https://cdn.testselector.com/quiz-app.css

# Should return:
# HTTP/2 200
# content-type: text/css
# cache-control: public, max-age=31536000, immutable

# Test JS file
curl -I https://cdn.testselector.com/quiz-app.js

# Should return:
# HTTP/2 200
# content-type: application/javascript
# cache-control: public, max-age=31536000, immutable
```

**Expected Response Headers:**
- ✅ Status: 200 OK
- ✅ Content-Type: Correct MIME type
- ✅ Cache-Control: Long-term caching enabled
- ✅ Access-Control-Allow-Origin: * (for CORS)

---

## Step 3: Deploy WordPress Quiz Page

### Using WordPress REST API (Recommended)

1. **Navigate to wordpress-setup directory**
   ```bash
   cd /Users/mmkh/Documents/Galvanize_Projects/test-selector/wordpress-setup
   ```

2. **Create deployment script** (`deploy_quiz_page.py`):
   ```python
   import requests
   from requests.auth import HTTPBasicAuth

   # Load credentials
   with open('.wp-credentials', 'r') as f:
       WP_URL = f.readline().strip().split('=')[1]
       WP_USER = f.readline().strip().split('=')[1]
       WP_PASS = f.readline().strip().split('=')[1]

   auth = HTTPBasicAuth(WP_USER, WP_PASS)

   # Read quiz page HTML
   with open('templates/quiz-page.html', 'r') as f:
       content = f.read()

   # Wrap in Gutenberg HTML block
   wrapped_content = f"<!-- wp:html -->\n{content}\n<!-- /wp:html -->"

   # Create or update quiz page
   page_data = {
       "title": "Take the Quiz",
       "content": wrapped_content,
       "status": "publish",
       "slug": "quiz",
       "template": "wp-custom-template-custom-template-blank"
   }

   # Check if page exists
   response = requests.get(
       f"{WP_URL}/wp-json/wp/v2/pages?slug=quiz",
       auth=auth
   )

   if response.json():
       # Update existing page
       page_id = response.json()[0]['id']
       response = requests.post(
           f"{WP_URL}/wp-json/wp/v2/pages/{page_id}",
           json=page_data,
           auth=auth
       )
   else:
       # Create new page
       response = requests.post(
           f"{WP_URL}/wp-json/wp/v2/pages",
           json=page_data,
           auth=auth
       )

   if response.status_code in [200, 201]:
       print(f"✅ Quiz page deployed successfully!")
       print(f"   URL: {WP_URL}/quiz")
   else:
       print(f"❌ Error: {response.status_code}")
       print(response.text)
   ```

3. **Run deployment**
   ```bash
   python3 deploy_quiz_page.py
   ```

### Using WordPress Admin (Manual)

1. **Login to WordPress Admin**
   - Go to: `https://testselector.com/wp-admin`

2. **Create New Page**
   - Pages → Add New
   - Title: "Take the Quiz"
   - Slug: `quiz`

3. **Add HTML Block**
   - Click "+" → "HTML"
   - Paste content from `templates/quiz-page.html`

4. **Assign Custom Template**
   - Sidebar → Template → "Custom Template Blank"

5. **Publish Page**
   - Click "Publish" button
   - Visit: `https://testselector.com/quiz`

---

## Step 4: Test Live Quiz

### Functional Testing Checklist

1. **Page Load**
   - [ ] Page loads without errors
   - [ ] No JavaScript console errors
   - [ ] Quiz container appears
   - [ ] Loading spinner shows briefly

2. **Quiz Flow (11 Questions)**
   - [ ] Q1: Purpose selection (Student only)
   - [ ] Q2: Target country dropdown
   - [ ] Q3: Universities in mind (Yes/No)
   - [ ] Q4: University search (if yes) or skip
   - [ ] Q5: Current country dropdown
   - [ ] Q6: Current city (dynamic based on Q5)
   - [ ] Q7: Budget selection (optional)
   - [ ] Q8: Timeline dropdown
   - [ ] Q9: Test format selection
   - [ ] Q10: Test location selection
   - [ ] Q11: Test history selection

3. **Lead Capture Modal**
   - [ ] Modal appears after Q11
   - [ ] Name field works (required)
   - [ ] Email field works (required)
   - [ ] Phone field validates E.164 format
   - [ ] Error messages display correctly
   - [ ] Submit button works

4. **Results Page**
   - [ ] Recommendations display
   - [ ] Test details show correctly
   - [ ] No backend errors

5. **Mobile Testing**
   - [ ] Test on iPhone (375px width)
   - [ ] Test on Android (414px width)
   - [ ] Test on tablet (768px width)
   - [ ] All responsive breakpoints work

6. **Browser Testing**
   - [ ] Chrome/Edge (Chromium)
   - [ ] Firefox
   - [ ] Safari
   - [ ] Mobile Safari (iOS)
   - [ ] Chrome Mobile (Android)

### Performance Testing

```bash
# Test page speed
curl -w "@curl-format.txt" -o /dev/null -s "https://testselector.com/quiz"

# Check resource loading
curl -I https://cdn.testselector.com/quiz-app.js
curl -I https://cdn.testselector.com/quiz-app.css
curl -I https://unpkg.com/react@18/umd/react.production.min.js
curl -I https://unpkg.com/react-dom@18/umd/react-dom.production.min.js
```

**Performance Targets:**
- ✅ Page load: < 3 seconds
- ✅ First Contentful Paint: < 1.5 seconds
- ✅ Time to Interactive: < 3.5 seconds
- ✅ Total bundle size: < 150 KB (including React)

---

## Step 5: Update Version Numbers

When deploying updates, increment version numbers:

1. **Update version in WordPress template**
   ```html
   <link rel="stylesheet" href="https://cdn.testselector.com/quiz-app.css?v=1.0.1">
   <script src="https://cdn.testselector.com/quiz-app.js?v=1.0.1"></script>
   ```

2. **Clear CDN cache** (if needed)
   ```bash
   # CloudFlare
   curl -X POST "https://api.cloudflare.com/client/v4/zones/{zone_id}/purge_cache" \
     -H "Authorization: Bearer {api_token}" \
     -H "Content-Type: application/json" \
     --data '{"files":["https://cdn.testselector.com/quiz-app.js","https://cdn.testselector.com/quiz-app.css"]}'
   ```

---

## Rollback Procedure

If issues occur after deployment:

1. **Revert to previous version**
   ```html
   <!-- Change version number back -->
   <link rel="stylesheet" href="https://cdn.testselector.com/quiz-app.css?v=1.0.0">
   <script src="https://cdn.testselector.com/quiz-app.js?v=1.0.0"></script>
   ```

2. **Keep old versions on CDN**
   ```
   cdn.testselector.com/
   ├── quiz-app.js        (latest)
   ├── quiz-app.css       (latest)
   ├── v1.0.0/
   │   ├── quiz-app.js
   │   └── quiz-app.css
   └── v1.0.1/
       ├── quiz-app.js
       └── quiz-app.css
   ```

---

## Monitoring & Analytics

### Google Analytics 4 Setup

Add to quiz page:
```html
<!-- Google Analytics -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-XXXXXXXXXX"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'G-XXXXXXXXXX');
</script>
```

### Key Metrics to Track
- Quiz starts (session_id created)
- Question completion rate
- Lead capture rate
- Quiz abandonment (which question)
- Time to complete quiz
- Results page views

---

## Troubleshooting

### Issue: Quiz doesn't load

**Check:**
1. Browser console for JavaScript errors
2. Network tab for failed resource loads
3. CDN URLs are accessible
4. React is loaded before quiz-app.js

**Fix:**
```bash
# Test CDN accessibility
curl https://cdn.testselector.com/quiz-app.js
curl https://cdn.testselector.com/quiz-app.css

# Check if React is available
curl https://unpkg.com/react@18/umd/react.production.min.js
```

### Issue: API connection errors

**Check:**
1. Backend API is running
2. CORS is enabled
3. API URL in build is correct

**Fix:**
```bash
# Verify API endpoint
curl https://quiz.testselector.com/api/v1/quiz/start \
  -X POST \
  -H "Content-Type: application/json" \
  -d '{"persona_type":"student"}'

# Should return 200 with session_id
```

### Issue: Phone validation errors

**Check:**
- Phone format is E.164: `+12025551234`
- Backend validation is working

**Test:**
```bash
curl -X POST 'http://localhost:8000/api/v1/quiz/capture-lead' \
  -H 'Content-Type: application/json' \
  -d '{
    "session_id":"test-session",
    "name":"Test User",
    "email":"test@example.com",
    "phone":"+12025551234"
  }'
```

---

## Security Checklist

- [ ] Backend API uses HTTPS
- [ ] CORS configured for production domain only
- [ ] E.164 phone validation enabled
- [ ] Email validation enabled
- [ ] No sensitive data in frontend bundle
- [ ] CSP headers configured (if applicable)
- [ ] Rate limiting on backend endpoints

---

## Deployment Complete!

Quiz should now be live at: **https://testselector.com/quiz**

Next steps:
1. Monitor user feedback
2. Track completion rates
3. A/B test question wording
4. Add more test providers
5. Enhance university search with autocomplete

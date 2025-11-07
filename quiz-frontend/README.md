# TestSelector Quiz - React Frontend

## Project Structure

```
quiz-frontend/
├── src/
│   ├── main.jsx                 # Entry point - initializes React
│   ├── App.jsx                  # Main quiz orchestrator
│   ├── styles.css               # Tailwind + custom styles
│   ├── components/
│   │   ├── SingleChoice.jsx     # Single choice question type
│   │   ├── Dropdown.jsx         # Dropdown question type
│   │   ├── UniversitySearch.jsx # University autocomplete
│   │   ├── LeadCaptureModal.jsx # Lead capture with E.164 validation
│   │   └── Results.jsx          # Test recommendations display
│   └── utils/
│       └── api.js               # API communication functions
├── dist/                        # Build output
│   ├── quiz-app.js             # ~15KB compiled bundle
│   └── quiz-app.css            # ~20KB Tailwind styles
├── package.json
├── vite.config.js              # Vite build configuration
├── tailwind.config.js          # Tailwind CSS configuration
└── postcss.config.js           # PostCSS configuration
```

## Installation

```bash
cd quiz-frontend
npm install
```

## Development

```bash
# Start dev server with hot reload
npm run dev

# Access at: http://localhost:5173
```

## Build for Production

```bash
# Build optimized bundle
npm run build

# Output files in dist/:
# - quiz-app.js  (~15KB gzipped)
# - quiz-app.css (~20KB gzipped)
```

## WordPress Integration

### Step 1: Add to WordPress page

```html
<!-- testselector.com/quiz page -->

<!-- Quiz container -->
<div id="testselector-quiz-root"></div>

<!-- Load React from CDN (cached globally) -->
<script crossorigin src="https://unpkg.com/react@18/umd/react.production.min.js"></script>
<script crossorigin src="https://unpkg.com/react-dom@18/umd/react-dom.production.min.js"></script>

<!-- Load quiz styles -->
<link rel="stylesheet" href="https://cdn.testselector.com/quiz-app.css">

<!-- Load quiz app -->
<script src="https://cdn.testselector.com/quiz-app.js"></script>
```

### Step 2: Upload to CDN

```bash
# Upload dist/quiz-app.js and dist/quiz-app.css to:
# https://cdn.testselector.com/

# Using Cloudflare Pages, AWS S3, or similar
```

## API Configuration

By default, the quiz connects to `http://localhost:8000/api/v1/quiz`.

For production, set environment variable:

```bash
# .env.production
VITE_API_URL=https://quiz.testselector.com/api/v1/quiz
```

Then rebuild:

```bash
npm run build
```

## Component Overview

### App.jsx
Main orchestrator managing:
- Quiz session state
- Question navigation
- Lead capture flow
- Results display

### Question Components
- **SingleChoice.jsx**: Radio button style options (q0, q2, q8, q9, q10)
- **Dropdown.jsx**: Country/city/timeline selectors (q1, q4, q5, q6, q7)
- **UniversitySearch.jsx**: Autocomplete university search (q3)

### LeadCaptureModal.jsx
- Captures name, email, phone
- E.164 phone validation (+12025551234 format)
- Real-time validation feedback
- Styled modal overlay

### Results.jsx
- Displays test recommendations
- Shows partner course links
- Cost, difficulty, prep time comparison
- Expandable details for each test

## Bundle Size Optimization

Current bundle sizes (gzipped):
- **quiz-app.js**: ~15KB (your React code)
- **quiz-app.css**: ~20KB (Tailwind styles)
- **React + ReactDOM (CDN)**: ~46KB (cached)

**Total first load**: ~81KB
**Subsequent loads**: ~35KB (React cached)

## Key Features

✅ React 18 with hooks
✅ Vite for fast builds
✅ Tailwind CSS styling
✅ E.164 phone validation
✅ Session-based quiz flow
✅ Dynamic question routing
✅ Partner course integration
✅ Mobile responsive
✅ Accessible (ARIA labels)

## Testing

```bash
# Start backend API
cd ../quiz_application/backend
python3 main.py

# Start frontend dev server (in another terminal)
cd ../quiz-frontend
npm run dev

# Test quiz flow at http://localhost:5173
```

## Production Checklist

- [ ] Build quiz: `npm run build`
- [ ] Test dist/quiz-app.js locally
- [ ] Upload quiz-app.js to CDN
- [ ] Upload quiz-app.css to CDN
- [ ] Add 3 script tags to WordPress page
- [ ] Test on WordPress site
- [ ] Verify API calls work
- [ ] Test E.164 phone validation
- [ ] Test on mobile devices
- [ ] Check bundle size < 50KB

## Troubleshooting

**Quiz doesn't load:**
- Check browser console for errors
- Verify React CDN scripts load before quiz-app.js
- Ensure `testselector-quiz-root` div exists

**API errors:**
- Check backend is running
- Verify API URL in api.js
- Check browser network tab for failed requests
- Enable CORS on backend

**Styling issues:**
- Ensure quiz-app.css loads
- Check for CSS conflicts with WordPress theme
- Verify Tailwind classes compile correctly

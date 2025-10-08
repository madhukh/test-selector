# WordPress Page Management - TestSelector

## Overview

Clean, modern Tailwind CSS-based pages managed via WordPress REST API.

**Architecture:**
- ✅ **No Elementor** - Disabled for cleaner HTML
- ✅ **Tailwind CSS** - Modern utility-first styling via CDN
- ✅ **Consistent Design** - Shared header/footer across all pages
- ✅ **Git-Based Content** - HTML templates stored in `templates/` folder
- ✅ **Gutenberg HTML Blocks** - Bypasses WordPress wpautop filter for clean HTML

## Problem Solved

WordPress's `wpautop` filter was automatically converting newlines to `<br>` tags and wrapping content in `<p>` tags, breaking the HTML structure.

**Solution**: Wrap content in Gutenberg HTML blocks (`<!-- wp:html -->content<!-- /wp:html -->`) which bypasses wpautop processing while preserving clean HTML structure.

## File Structure

```
wordpress-setup/
├── templates/                      # HTML content for each page (Tailwind styled)
│   ├── home.html
│   ├── about.html
│   ├── privacy.html
│   ├── terms.html
│   └── contact.html
├── fix_wordpress_properly.py       # ✅ RECOMMENDED - Working solution with Gutenberg blocks
├── create_blank_template.py        # Helper with nuclear CSS and wrapper functions
├── update_all_pages_nuclear.py    # Batch update all pages
├── install_blank_template.py       # Install Code Snippets plugin via REST API
└── README.md                       # This file
```

## How to Update Pages

### Recommended Method (Gutenberg HTML Blocks)

**Update individual page** (modify `fix_wordpress_properly.py` with page ID and template file):
```bash
python fix_wordpress_properly.py
```

**Update all pages at once**:
```bash
python update_all_pages_nuclear.py
```

This method:
- ✅ Bypasses WordPress wpautop filter (no `<p>` and `<br>` tag insertion)
- ✅ Preserves clean HTML structure
- ✅ Includes Tailwind CSS setup and custom header/footer
- ✅ Hides WordPress theme elements with nuclear CSS

## Template Format

HTML templates should contain **content only** (no `<html>`, `<head>`, or `<body>` tags).

The update scripts automatically wrap content with:
- Gutenberg HTML block wrapper (`<!-- wp:html -->content<!-- /wp:html -->`)
- Tailwind CSS CDN
- Custom Tailwind configuration (Inter font)
- Nuclear CSS to hide WordPress theme elements
- Consistent header (logo + navigation, sticky positioning)
- Consistent footer (links + copyright)

**Example Template:**
```html
<!-- templates/example.html -->
<div class="min-h-screen bg-white">
  <div class="mx-auto max-w-4xl px-6 py-16">
    <h1 class="text-5xl font-extrabold text-gray-900">Page Title</h1>
    <p class="text-lg text-gray-600">Content goes here...</p>
  </div>
</div>
```

**The wrapper function (`wrap_with_nuclear_override()`) in `create_blank_template.py` adds:**
1. Tailwind CSS CDN and config
2. Google Fonts (Inter)
3. Nuclear CSS overrides
4. Custom header with navigation
5. Page content (from template)
6. Custom footer with links

## Tailwind CSS Usage

All pages use Tailwind CSS v3 via CDN with Inter font.

**Common Patterns:**

### Hero Section
```html
<section class="bg-gradient-to-br from-blue-50 to-indigo-50 py-20">
  <div class="mx-auto max-w-7xl px-6 text-center">
    <h1 class="text-5xl font-extrabold text-gray-900">
      Headline
    </h1>
    <p class="mt-6 text-xl text-gray-600">
      Subheadline
    </p>
  </div>
</section>
```

### Card Grid
```html
<div class="grid grid-cols-1 md:grid-cols-3 gap-8">
  <div class="rounded-2xl border-2 border-gray-200 p-8 hover:border-blue-500 transition">
    <h3 class="text-2xl font-bold text-blue-600">Card Title</h3>
    <p class="text-gray-600">Card content...</p>
  </div>
</div>
```

### CTA Button
```html
<a href="https://quiz.testselector.com" target="_blank"
   class="inline-flex rounded-xl bg-gradient-to-r from-blue-600 to-indigo-600 px-8 py-4 text-lg font-semibold text-white shadow-lg hover:from-blue-700 hover:to-indigo-700 transform transition hover:-translate-y-1">
  Take The Free Quiz →
</a>
```

## WordPress Configuration

**Current Setup:**
- **Site**: https://testselector.com
- **Hosting**: Hostinger
- **Theme**: Default WordPress theme (styling disabled via CSS)
- **Elementor**: Disabled
- **Custom Header/Footer**: Injected via `update_page.py`

**Pages Created:**
1. Home (`/home`) - ID: 47
2. About (`/about`) - ID: 48
3. Privacy Policy (`/privacy-policy`) - ID: 49
4. Terms of Service (`/terms-of-service`) - ID: 50
5. Contact (`/contact`) - ID: 51

## Development Workflow

1. **Edit HTML** - Modify templates in `templates/` folder
2. **Test Locally** - Preview HTML in browser (optional)
3. **Update WordPress** - Run `update_page.py` script
4. **Commit to Git** - Save changes to version control
5. **Verify** - Check live page at testselector.com

## Consistency Guidelines

**Header:**
- Logo: "TestSelector" (gradient blue to purple)
- Navigation: About, Take Quiz (button)
- Sticky positioning for better UX

**Footer:**
- Links: About, Terms, Privacy, Contact
- Copyright: "© 2025 TestSelector. A sister initiative of Galvanize Test Prep."

**Color Scheme:**
- Primary: Blue-600 (`#2563eb`)
- Secondary: Indigo-600 (`#4f46e5`)
- Gradients: Blue to Purple/Indigo
- Background: White with subtle gray gradients
- Text: Gray-900 (headings), Gray-600 (body)

**Typography:**
- Font: Inter (Google Fonts)
- Headings: Extrabold (800)
- Body: Regular (400-500)

## Technical Details

### Gutenberg HTML Block Wrapper
All content is wrapped in Gutenberg HTML blocks to bypass WordPress's wpautop filter:
```html
<!-- wp:html -->
<script src="https://cdn.tailwindcss.com"></script>
<!-- Nuclear CSS and Tailwind config -->
<div id="testselector-content">
  <!-- Header, Content, Footer -->
</div>
<!-- /wp:html -->
```

### Nuclear CSS Strategy
Aggressive CSS rules (`!important` declarations) to completely override WordPress theme:
- Hides: Admin bar, site header, page titles, theme footer, sidebars
- Preserves: Custom header (`.testselector-header`), custom footer (`.testselector-footer`)
- Forces: Full width layout, Inter font globally
- Applies: 100vw width to content container

### WordPress REST API Usage
```python
# Update page via REST API
response = requests.post(
    f"{WP_URL}/wp-json/wp/v2/pages/{page_id}",
    json={"title": title, "content": full_content, "status": "publish"},
    auth=HTTPBasicAuth(USERNAME, PASSWORD)
)
```

## Lessons Learned

1. **WordPress wpautop Filter** - Major HTML corruption source; Gutenberg HTML blocks bypass this
2. **Don't Fight WordPress** - Use Gutenberg blocks instead of trying to completely bypass the editor
3. **CSS Specificity** - `!important` required for theme overrides, but use strategically
4. **No Full HTML Wrapper** - Never wrap content in `<html><head><body>` - WordPress provides these
5. **REST API Power** - WordPress REST API enables programmatic updates without admin panel

## Notes

- **No WordPress Plugin** - Direct REST API usage is cleaner
- **No Elementor** - Tailwind provides better control and cleaner HTML
- **Version Control** - All HTML templates in Git, not WordPress database
- **Fast Updates** - Scripts update any page in seconds
- **Consistent Design** - Shared wrapper function ensures uniformity

## Current Status

✅ **All 5 pages successfully updated**:
- Home (ID: 47) - https://testselector.com/home
- About (ID: 48) - https://testselector.com/about
- Privacy Policy (ID: 49) - https://testselector.com/privacy-policy
- Terms of Service (ID: 50) - https://testselector.com/terms-of-service
- Contact (ID: 51) - https://testselector.com/contact

✅ **Clean HTML rendering** - No wpautop interference
✅ **Consistent design** - Tailwind styling working across all pages
✅ **WordPress theme hidden** - Nuclear CSS successfully hiding theme elements

## Future Enhancements

- [ ] Add blog post templates
- [ ] Create test comparison page templates
- [ ] Build landing page variants for A/B testing
- [ ] Add country-specific landing pages
- [ ] Integrate with quiz.testselector.com for inline quiz
- [ ] Self-host Tailwind CSS for better performance
- [ ] Add schema markup for SEO
- [ ] Implement lazy loading for images

# Yoast SEO Manual Configuration Guide

## Why Manual Configuration is Required

Yoast SEO meta fields (`_yoast_wpseo_focuskw`, `_yoast_wpseo_title`, etc.) are **not exposed via WordPress REST API** by default. They must be configured either:
1. Manually through WordPress admin (recommended for now)
2. Via custom plugin/code to expose REST API fields
3. Via direct database update (risky)

## Step-by-Step Configuration for Each Page

### 1. Homepage (Page ID: 47)
**URL**: https://testselector.com/wp-admin/post.php?post=47&action=edit

**Focus Keyphrase**: `english test selector`

**SEO Title**: `English Test Selector: Find Your Perfect Test in 3 Minutes`

**Meta Description**:
```
Find your perfect English test in 3 minutes. Get personalized TOEFL, IELTS, PTE or Duolingo recommendations based on your study destination, timeline and goals.
```

**Advanced Settings**:
- Allow search engines to show this page: **Yes** (index)
- Canonical URL: Leave default

---

### 2. TOEFL Guide (Page ID: 136)
**URL**: https://testselector.com/wp-admin/post.php?post=136&action=edit

**Focus Keyphrase**: `toefl test guide`

**SEO Title**: `Complete TOEFL Guide 2025: Format, Scoring & Requirements`

**Meta Description**:
```
Complete TOEFL iBT guide 2025: test format, scoring, acceptance, prep tips. Learn if TOEFL is right for your study abroad goals in USA, Canada, UK.
```

**Advanced Settings**:
- Allow search engines to show this page: **Yes** (index)

---

### 3. IELTS Guide (Page ID: 137)
**URL**: https://testselector.com/wp-admin/post.php?post=137&action=edit

**Focus Keyphrase**: `ielts test guide`

**SEO Title**: `Complete IELTS Guide 2025: Format, Band Scores & Acceptance`

**Meta Description**:
```
Complete IELTS Academic guide 2025: test format, band scores, acceptance, preparation. Perfect for UK, Australia, Canada university applications.
```

**Advanced Settings**:
- Allow search engines to show this page: **Yes** (index)

---

### 4. PTE Guide (Page ID: 138)
**URL**: https://testselector.com/wp-admin/post.php?post=138&action=edit

**Focus Keyphrase**: `pte academic guide`

**SEO Title**: `Complete PTE Guide 2025: AI Scoring, Format & Fast Results`

**Meta Description**:
```
Complete PTE Academic guide 2025: AI scoring, 48-hour results, test format. Fast, fair English test for Australia, UK and New Zealand universities.
```

**Advanced Settings**:
- Allow search engines to show this page: **Yes** (index)

---

### 5. Duolingo Guide (Page ID: 140)
**URL**: https://testselector.com/wp-admin/post.php?post=140&action=edit

**Focus Keyphrase**: `duolingo english test guide`

**SEO Title**: `Duolingo English Test Guide 2025: $59 At-Home Test`

**Meta Description**:
```
Complete Duolingo English Test guide 2025: $59 at-home test, 1-hour duration, 48-hour results. Affordable English proficiency for study abroad.
```

**Advanced Settings**:
- Allow search engines to show this page: **Yes** (index)

---

### 6. How It Works (Page ID: 168)
**URL**: https://testselector.com/wp-admin/post.php?post=168&action=edit

**Focus Keyphrase**: `how test selector works`

**SEO Title**: `How TestSelector Works: 3-Step English Test Match`

**Meta Description**:
```
Find your perfect English test in 3 simple steps. No signup required, completely free, instant personalized recommendations for TOEFL, IELTS, PTE or Duolingo.
```

**Advanced Settings**:
- Allow search engines to show this page: **Yes** (index)

---

### 7. About (Page ID: 170)
**URL**: https://testselector.com/wp-admin/post.php?post=170&action=edit

**Focus Keyphrase**: `about test selector`

**SEO Title**: `About TestSelector: Honest English Test Recommendations`

**Meta Description**:
```
Learn about TestSelector's mission to help students find the right English test. Context-based recommendations, not generic comparisons. Transparent and student-focused.
```

**Advanced Settings**:
- Allow search engines to show this page: **Yes** (index)

---

### 8. Contact (Page ID: 172)
**URL**: https://testselector.com/wp-admin/post.php?post=172&action=edit

**Focus Keyphrase**: `contact test selector`

**SEO Title**: `Contact TestSelector: Questions About English Tests`

**Meta Description**:
```
Contact TestSelector for questions about the quiz, recommendations, partnerships or technical support. Email: hello@testselector.com
```

**Advanced Settings**:
- Allow search engines to show this page: **Yes** (index)

---

### 9. Privacy Policy (Page ID: 49)
**URL**: https://testselector.com/wp-admin/post.php?post=49&action=edit

**Focus Keyphrase**: `test selector privacy policy`

**SEO Title**: `Privacy Policy - TestSelector.com`

**Meta Description**:
```
TestSelector.com Privacy Policy: How we collect, use and protect your data. GDPR-compliant privacy practices for our English test recommendation quiz.
```

**Advanced Settings**:
- Allow search engines to show this page: **No** (noindex)
- Reason: Legal pages typically don't need indexation

---

### 10. Terms of Service (Page ID: 50)
**URL**: https://testselector.com/wp-admin/post.php?post=50&action=edit

**Focus Keyphrase**: `test selector terms`

**SEO Title**: `Terms of Service - TestSelector.com`

**Meta Description**:
```
TestSelector.com Terms of Service: User responsibilities, disclaimers and legal information for our free English test recommendation service.
```

**Advanced Settings**:
- Allow search engines to show this page: **No** (noindex)

---

### 11. By Country (Page ID: 174)
**URL**: https://testselector.com/wp-admin/post.php?post=174&action=edit

**Focus Keyphrase**: `english tests by country`

**SEO Title**: `English Tests by Country: Country-Specific Requirements`

**Meta Description**:
```
Find country-specific English test requirements for study abroad. Explore TOEFL, IELTS, PTE and Duolingo acceptance by destination country.
```

**Advanced Settings**:
- Allow search engines to show this page: **Yes** (index)

---

### 12. Comparisons (Page ID: 175)
**URL**: https://testselector.com/wp-admin/post.php?post=175&action=edit

**Focus Keyphrase**: `english test comparisons`

**SEO Title**: `English Test Comparisons: TOEFL vs IELTS vs PTE vs Duolingo`

**Meta Description**:
```
Compare English proficiency tests side-by-side. Detailed comparisons of TOEFL, IELTS, PTE and Duolingo for study abroad applications.
```

**Advanced Settings**:
- Allow search engines to show this page: **Yes** (index)

---

### 13. Blog (Page ID: 176)
**URL**: https://testselector.com/wp-admin/post.php?post=176&action=edit

**Focus Keyphrase**: `test selector blog`

**SEO Title**: `TestSelector Blog: English Test Tips & Study Abroad Advice`

**Meta Description**:
```
Expert advice on English proficiency tests, study abroad applications, and test preparation strategies. Updated guides for TOEFL, IELTS, PTE and Duolingo.
```

**Advanced Settings**:
- Allow search engines to show this page: **Yes** (index)

---

### 14. Cookie Policy (Page ID: 177)
**URL**: https://testselector.com/wp-admin/post.php?post=177&action=edit

**Focus Keyphrase**: `test selector cookies`

**SEO Title**: `Cookie Policy - TestSelector.com`

**Meta Description**:
```
TestSelector.com Cookie Policy: How we use cookies to improve your experience and provide personalized English test recommendations.
```

**Advanced Settings**:
- Allow search engines to show this page: **No** (noindex)

---

## Quick Configuration Steps

For each page:

1. **Open page in WordPress admin** (use URLs above)
2. **Scroll down to "Yoast SEO" meta box** (below content editor)
3. **Enter Focus Keyphrase** in the designated field
4. **Click "Edit snippet"** to expand SEO title and meta description fields
5. **Paste the SEO Title** (exactly as shown above)
6. **Paste the Meta Description** (exactly as shown above)
7. **Click Advanced tab** (if needed to set indexation)
8. **Click "Update"** button to save

## Bulk Configuration Tips

**Time-saving approach:**
1. Open all 14 page edit URLs in separate browser tabs
2. Copy/paste the focus keyphrase, title, and description for each
3. Update all pages in sequence
4. Should take approximately 15-20 minutes total

## Verification Checklist

After updating all pages, verify:

- [ ] All 14 pages have green or orange SEO scores in Yoast
- [ ] No pages show "No focus keyphrase" error
- [ ] Meta descriptions are 120-160 characters
- [ ] SEO titles are 50-60 characters
- [ ] Legal pages (Privacy, Terms, Cookie) are set to "noindex"
- [ ] All other pages are set to "index"

## XML Sitemap Configuration

After updating all pages:

1. Go to **SEO → General → Features**
2. Ensure **XML sitemaps** toggle is ON
3. Click **"See the XML sitemap"** link
4. Verify all indexed pages appear in sitemap
5. Submit to Google Search Console: https://testselector.com/sitemap_index.xml

## Why This Matters for SEO

**Focus Keyphrase Benefits:**
- Yoast analyzes content against this keyword
- Highlights optimization opportunities
- Ensures keyword appears in critical places (H1, meta, first paragraph)

**Meta Title Benefits:**
- Primary ranking signal for search engines
- First thing users see in search results
- 50-60 characters is optimal length

**Meta Description Benefits:**
- Influences click-through rate from search results
- Not a direct ranking factor, but affects user behavior
- 120-160 characters shows fully in search results

**Indexation Settings:**
- Content pages = INDEX (want search engines to find them)
- Legal pages = NOINDEX (required but not valuable for search)
- Prevents duplicate content issues

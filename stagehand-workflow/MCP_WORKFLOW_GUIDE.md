# ETS TOEFL Institution Scraper - MCP Workflow Implementation

## Page Structure (From Manual Inspection)

### Search Elements
- **Search Input:** `#tofelSearchInput`
- **Search Button:** `#tofelSearchButton`

### Result Elements (Accordion Format)
- **Accordion Button:** `.accordion-button` (contains institution name + location)
- **Institution Name:** First `<span>` inside `.accordion-button`
- **Location:** `<small>` inside `.accordion-button`
- **DI Code:** First `<li>` in `.accordion-body` (format: "DI Code: 0001")

## MCP Tool Workflow (5 Steps)

### Step 1: Enter Search Term
```javascript
mcp__galvanize__ui_act({
  instruction: "Enter '0001' into the search field with id 'tofelSearchInput'",
  page_context: "https://www.ets.org/india/toefl-destinations-search-institutions-accepting-toefl-scores.html"
})
```

### Step 2: Click Search Button
```javascript
mcp__galvanize__ui_act({
  instruction: "Click the search button with id 'tofelSearchButton'",
  page_context: "https://www.ets.org/india/toefl-destinations-search-institutions-accepting-toefl-scores.html"
})
```

### Step 3: Wait for Results
Wait ~2 seconds for accordion results to appear

### Step 4: Click First Result to Expand
```javascript
mcp__galvanize__ui_act({
  instruction: "Click the first element with class 'accordion-button' to expand the result",
  page_context: "https://www.ets.org/india/toefl-destinations-search-institutions-accepting-toefl-scores.html"
})
```

### Step 5: Extract Data
```javascript
mcp__galvanize__ui_extract({
  instruction: "Extract the institution name from the accordion button span text, the DI code from the first li element text in the accordion body (remove 'DI Code: ' prefix), and the location from the small tag in the accordion button",
  schema: JSON.stringify({
    official_name_from_ets: "string",
    confirmed_di_code_from_ets: "string",
    location_from_ets: "string"
  })
})
```

## Complete Workflow Example

```javascript
async function scrapeInstitution(diCode) {
  const baseUrl = "https://www.ets.org/india/toefl-destinations-search-institutions-accepting-toefl-scores.html";

  // Step 1 & 2: Search by DI Code
  await mcp__galvanize__ui_act({
    instruction: `Navigate to the page, enter '${diCode}' into the search field with id 'tofelSearchInput', and click the search button with id 'tofelSearchButton'`,
    page_context: baseUrl
  });

  // Wait for results
  await sleep(2000);

  // Step 4: Expand first result
  await mcp__galvanize__ui_act({
    instruction: "Click the first element with class 'accordion-button' to expand the result",
    page_context: baseUrl
  });

  // Step 5: Extract data
  const result = await mcp__galvanize__ui_extract({
    instruction: "Extract the institution name from the first span inside the accordion button (not the small tag), extract the DI code from the first li element in the accordion body after 'DI Code: ', and extract the location from the small tag inside the accordion button",
    schema: JSON.stringify({
      official_name_from_ets: "string",
      confirmed_di_code_from_ets: "string",
      location_from_ets: "string"
    })
  });

  return result;
}
```

## Fallback Strategy (Search by Name + Country)

If DI code search returns no results:

```javascript
await mcp__galvanize__ui_act({
  instruction: `Navigate to the page, enter '${organizationName}' into the search field with id 'tofelSearchInput', and click the search button with id 'tofelSearchButton'`,
  page_context: baseUrl
});
```

Note: The ETS search field accepts both institution names and DI codes in the same input field.

## Expected HTML Structure

### Before Expansion:
```html
<button class="accordion-button collapsed" data-bs-target="#tdIDbody-0">
  <span>IDEA Institute of Management & Technology<small>Ahmedabad, India</small></span>
</button>
```

### After Expansion:
```html
<div id="tdIDbody-0" class="accordion-collapse collapse show">
  <div class="accordion-body">
    <div class="tofel-destinations-result-content">
      <ul>
        <li><strong>DI Code: </strong>0001</li>
        <li><strong>Location: </strong>Ahmedabad, India</li>
        <li><strong>Website: </strong><a href="...">www.example.com</a></li>
      </ul>
    </div>
  </div>
</div>
```

## Data Extraction Pattern

1. **Institution Name:**
   - Selector: `.accordion-button span` (first text node, before `<small>`)
   - Example: "IDEA Institute of Management & Technology"

2. **DI Code:**
   - Selector: `.accordion-body li:first-child`
   - Pattern: "DI Code: 0001"
   - Extract: Remove "DI Code: " prefix → "0001"

3. **Location:**
   - Selector: `.accordion-button small`
   - Example: "Ahmedabad, India"

## Error Handling

### No Results Found
- If accordion button doesn't appear after search → No match
- Retry with organization name instead of DI code

### Multiple Results
- Always take the first `.accordion-button` element
- Index: `[0]` or `:first` or use `destinations-title-0`

### Extraction Failures
- If DI code format is unexpected, use regex: `/DI Code:\s*(\d+)/`
- If institution name has HTML entities, decode them (e.g., `&amp;` → `&`)

## Rate Limiting
- **Delay between requests:** 5-10 seconds (random)
- **Max retries:** 3 attempts per record
- **Timeout:** 30 seconds per search

## Testing Checklist

- [ ] Search by DI code "0001" works
- [ ] Search by institution name "Harvard" works
- [ ] Accordion expands correctly
- [ ] DI code extracted without "DI Code: " prefix
- [ ] Institution name extracted without location
- [ ] Location extracted correctly
- [ ] No results scenario handled
- [ ] Multiple results (take first) handled

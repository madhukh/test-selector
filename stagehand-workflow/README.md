# ETS TOEFL Institution Scraper - Stagehand MCP Workflow

Automated workflow to scrape official institution names and DI codes from the ETS TOEFL website using Galvanize MCP Stagehand tools.

## Overview

This workflow uses three Galvanize MCP Stagehand tools:

1. **`mcp__galvanize__ui_analyze_page`** - Analyze the ETS page structure
2. **`mcp__galvanize__ui_act`** - Perform UI actions (enter search terms, click buttons)
3. **`mcp__galvanize__ui_extract`** - Extract data from search results

## Files

- **`ets_scraper.py`** - Python implementation (template with MCP integration points)
- **`ets_scraper_mcp.js`** - Node.js implementation (ready for MCP tool calls)
- **`README.md`** - This file

## Workflow Steps

### 1. Analyze Page Structure

```javascript
mcp__galvanize__ui_analyze_page({
  page_url: "https://www.ets.org/india/toefl-destinations-search-institutions-accepting-toefl-scores.html",
  focus_areas: "Institution search field, Location field, Search button, result card elements"
})
```

Saves structure to: `outputs/logs/ets_page_structure.json`

### 2. Search by DI Code

```javascript
mcp__galvanize__ui_act({
  instruction: "Enter '{di_code}' into the Institution search field and click the Search button",
  page_context: "https://www.ets.org/india/toefl-destinations-search-institutions-accepting-toefl-scores.html"
})
```

### 3. Extract Institution Data

```javascript
mcp__galvanize__ui_extract({
  instruction: "Extract the official institution name and DI code from the first search result card",
  schema: JSON.stringify({
    official_name_from_ets: "string",
    confirmed_di_code_from_ets: "string"
  })
})
```

### 4. Fallback: Search by Name + Country

If no result by DI code:

```javascript
mcp__galvanize__ui_act({
  instruction: "Enter '{org_name}' into the Institution search field, enter '{country}' into the Location field, and click the Search button",
  page_context: "https://www.ets.org/india/toefl-destinations-search-institutions-accepting-toefl-scores.html"
})
```

## Features

✅ **Retry Logic** - Maximum 3 attempts per record
✅ **Rate Limiting** - Random 5-10 second delay between requests
✅ **Dual Search Strategy** - Try DI code first, fallback to name + country
✅ **Structured Logging** - All actions logged to `outputs/logs/ets_scraper.log`
✅ **Pilot Mode** - Test on 10 records before full batch
✅ **CSV Export** - Results saved with new columns appended

## Usage

### Python Version

```bash
cd test-selector
python stagehand-workflow/ets_scraper.py
```

### Node.js Version

```bash
cd test-selector
node stagehand-workflow/ets_scraper_mcp.js
```

## Input Data

**File**: `data/TOEFL DI Programs FY26.xlsx`

Required columns:
- `DI Code` - Institution DI code
- `Organization Name` - Institution name
- `Country` - Institution country

## Output Files

### Main Output
- `outputs/toefl_di_programs_fy26_pilot.csv` - Pilot batch results (10 records)
- `outputs/toefl_di_programs_fy26_with_official.csv` - Full batch results

### Logs & Metadata
- `outputs/logs/ets_scraper.log` - Detailed execution log
- `outputs/logs/ets_page_structure.json` - Analyzed page structure
- `outputs/logs/mcp_tool_instructions.json` - MCP tool call examples

## Output Schema

Original columns + 2 new columns:

| Column | Type | Description |
|--------|------|-------------|
| `DI Code` | string | Original DI code from dataset |
| `Organization Name` | string | Original organization name |
| `Country` | string | Original country |
| `official_name_from_ets` | string | **NEW** - Official name scraped from ETS |
| `confirmed_di_code_from_ets` | string | **NEW** - DI code confirmed from ETS |

## Configuration

Edit configuration in the script:

```javascript
const CONFIG = {
    maxRetries: 3,           // Retry attempts per record
    minDelay: 5000,          // Minimum delay (ms)
    maxDelay: 10000,         // Maximum delay (ms)
    pilotBatchSize: 10       // Records in pilot run
};
```

## MCP Tool Integration

### Current Implementation

The scripts are **ready for MCP integration** but include placeholder calls for testing. To integrate with actual MCP tools:

1. Install Galvanize MCP client
2. Replace placeholder calls with actual MCP invocations
3. Handle MCP response parsing

### Example Integration Pattern

```javascript
// Placeholder (current)
const result = await extractInstitutionData();

// Actual MCP call (to implement)
const result = await galvanizeMCP.ui_extract({
    instruction: "Extract the official institution name and DI code from the first search result card",
    schema: JSON.stringify({
        official_name_from_ets: "string",
        confirmed_di_code_from_ets: "string"
    })
});
```

## Pilot Run Example

```
==============================================
SCRAPED MAPPING TABLE
==============================================
DI Code | Organization Name | Country | official_name_from_ets | confirmed_di_code_from_ets
---------------------------------------------------------------------------------------------------
1234 | Harvard University | USA | Harvard University | 1234
5678 | Oxford University | UK | University of Oxford | 5678
...

Summary:
  Total records: 10
  Successful matches: 8
  Match rate: 80.0%
  Failed matches: 2
==============================================
```

## Error Handling

- **Network errors**: Automatic retry with exponential backoff
- **No results**: Fallback to name + country search
- **Rate limiting**: Random 5-10s delay between requests
- **Max retries**: After 3 attempts, record marked as failed

## Logging

All actions are logged with timestamps:

```
2025-10-04T15:30:45.123Z - INFO - Loading data from data/TOEFL DI Programs FY26.xlsx
2025-10-04T15:30:46.456Z - INFO - Loaded 1500 records
2025-10-04T15:30:47.789Z - INFO - Processing pilot batch of 10 records
2025-10-04T15:30:48.012Z - INFO - Attempt 1/3 for DI Code: 1234
...
```

## Next Steps

1. **Test pilot batch** (10 records)
2. **Verify results** in CSV output
3. **Adjust retry/delay** if needed
4. **Run full batch** (all records)
5. **Merge with original dataset**

## Troubleshooting

**Issue**: No results found
**Solution**: Check if ETS website structure changed, update selectors in page structure

**Issue**: Rate limited
**Solution**: Increase delay between requests (edit CONFIG.maxDelay)

**Issue**: Extraction fails
**Solution**: Review `outputs/logs/ets_page_structure.json` and update extraction schema

## License

Internal use only - Galvanize Project

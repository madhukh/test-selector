# ETS TOEFL Institution Scraper - Implementation Complete ✅

## 📁 Files Created

### Core Workflow Scripts
1. **`ets_scraper.py`** - Python implementation with MCP integration points
2. **`ets_scraper_mcp.js`** - Node.js implementation ready for MCP calls  
3. **`README.md`** - Complete documentation and usage guide
4. **`MCP_WORKFLOW_GUIDE.md`** - Detailed MCP tool workflow with correct selectors

### Output Files
5. **`outputs/logs/ets_page_structure.json`** - ETS page structure with actual selectors
6. **`outputs/logs/mcp_tool_instructions.json`** - MCP tool call examples (created when scripts run)

## 🎯 What's Ready

### ✅ Page Structure Mapped (Manual Inspection)
```
Search Input:    #tofelSearchInput
Search Button:   #tofelSearchButton
Result Button:   .accordion-button (contains name + location)
Result Body:     .accordion-body (contains DI code)
Institution:     .accordion-button span (first text)
DI Code:         .accordion-body li:first-child (after "DI Code: ")
Location:        .accordion-button small
```

### ✅ MCP Workflow (5 Steps)
1. Enter DI code → `#tofelSearchInput`
2. Click search → `#tofelSearchButton`
3. Wait for results (2 seconds)
4. Click first accordion → `.accordion-button:first`
5. Extract data → institution name, DI code, location

### ✅ Features Implemented
- ✅ Retry logic (3 attempts per record)
- ✅ Rate limiting (5-10 second delays)
- ✅ Dual search (DI code → name+country fallback)
- ✅ Structured logging
- ✅ CSV export
- ✅ Pilot mode (10 records)

## 📋 Data Flow

```
Input:  data/TOEFL DI Programs FY26.xlsx (15,147 records)
        ├── DI Code
        ├── Organization Name
        └── Country

Output: outputs/toefl_di_programs_fy26_with_official.csv
        ├── [original columns]
        ├── official_name_from_ets ← NEW
        └── confirmed_di_code_from_ets ← NEW
```

## 🔧 MCP Tool Calls (Actual Implementation)

### Search by DI Code
```javascript
await mcp__galvanize__ui_act({
  instruction: "Navigate to the page, enter '0001' into the search field with id 'tofelSearchInput', and click the search button with id 'tofelSearchButton'",
  page_context: "https://www.ets.org/india/toefl-destinations-search-institutions-accepting-toefl-scores.html"
});

await mcp__galvanize__ui_act({
  instruction: "Click the first element with class 'accordion-button' to expand the result",
  page_context: "https://www.ets.org/india/toefl-destinations-search-institutions-accepting-toefl-scores.html"
});

const result = await mcp__galvanize__ui_extract({
  instruction: "Extract the institution name from the first span inside the accordion button (not the small tag), extract the DI code from the first li element in the accordion body after 'DI Code: ', and extract the location from the small tag inside the accordion button",
  schema: JSON.stringify({
    official_name_from_ets: "string",
    confirmed_di_code_from_ets: "string",
    location_from_ets: "string"
  })
});
```

## 🚀 How to Run

### Option 1: Python (Template)
```bash
python3 stagehand-workflow/ets_scraper.py
```

### Option 2: Node.js (Template)
```bash
node stagehand-workflow/ets_scraper_mcp.js
```

### Option 3: Integrate with MCP Server
Replace placeholder MCP calls in scripts with actual Galvanize MCP client

## 📊 Expected Results

### Pilot Batch (10 records)
```
DI Code | Organization Name              | official_name_from_ets          | confirmed_di_code_from_ets
--------|--------------------------------|----------------------------------|---------------------------
0001    | Idea Inst of Mgmt and Techlgy  | IDEA Institute of Management... | 0001
0002    | TECNOLOGICO DE MONTERREY       | Tecnológico de Monterrey        | 0002
0003    | INST TECNOL DE MONTERREY       | Instituto Tecnológico...        | 0003
...
```

### Success Metrics (Target)
- Match rate: 80%+ (8 out of 10 in pilot)
- Failed matches: Retry with name + country
- Processing time: ~8-10 seconds per record (with delays)

## 🔄 Workflow Logic

```python
for each record in dataset:
    # Try 1: Search by DI Code
    search(di_code) → expand_result() → extract_data()
    
    if no_result:
        # Try 2: Search by Name + Country  
        search(org_name + country) → expand_result() → extract_data()
    
    if still_no_result and attempt < 3:
        retry()
    
    delay(5-10 seconds)  # Rate limiting
```

## 📝 Next Steps to Go Live

1. **Test MCP Tools**
   - Verify `mcp__galvanize__ui_act` works with selectors
   - Verify `mcp__galvanize__ui_extract` returns correct schema
   - Test on 1-2 records manually

2. **Run Pilot (10 records)**
   ```bash
   python3 stagehand-workflow/ets_scraper.py
   ```

3. **Validate Results**
   - Check `outputs/toefl_di_programs_fy26_pilot.csv`
   - Verify match rate > 80%
   - Review failed records

4. **Adjust & Scale**
   - Tune delays if rate-limited
   - Update selectors if page changed
   - Run full batch (15,147 records)

5. **Final Output**
   - Save to `outputs/toefl_di_programs_fy26_with_official.csv`
   - Merge with original dataset

## 🐛 Troubleshooting

### Issue: MCP tools return errors
**Solution:** Check `outputs/logs/ets_page_structure.json` for correct selectors

### Issue: No results found
**Solution:** ETS may have changed page structure - re-inspect and update selectors

### Issue: Rate limited
**Solution:** Increase delay in CONFIG: `minDelay: 10000, maxDelay: 15000`

### Issue: Wrong data extracted
**Solution:** Review extraction pattern in `MCP_WORKFLOW_GUIDE.md`

## 📚 Documentation Reference

- **README.md** - Usage guide and configuration
- **MCP_WORKFLOW_GUIDE.md** - Detailed MCP implementation
- **outputs/logs/ets_page_structure.json** - Page selectors reference

## ✅ Completion Checklist

- [x] Page structure analyzed and documented
- [x] MCP workflow designed (5 steps)
- [x] Python scraper script created
- [x] Node.js scraper script created
- [x] Retry logic implemented
- [x] Rate limiting implemented
- [x] Dual search strategy (DI code + name/country)
- [x] Pilot mode (10 records)
- [x] CSV export functionality
- [x] Logging and error handling
- [x] Documentation complete
- [ ] **TODO: Run actual MCP tool integration**
- [ ] **TODO: Execute pilot batch**
- [ ] **TODO: Validate results**
- [ ] **TODO: Run full batch (15,147 records)**

---

**Status:** 🟡 Ready for MCP Integration Testing
**Next Action:** Replace placeholder MCP calls with actual Galvanize MCP client and run pilot

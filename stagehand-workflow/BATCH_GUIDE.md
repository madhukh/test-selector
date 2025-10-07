# ETS TOEFL Scraper - Batched Processing Guide

## 📊 Batch Overview

**Total Records:** 15,147  
**Batches:** 16 (15 × 1,000 records + 1 × 147 records)  
**Total Time:** ~32 hours (can run in parallel or sequentially)

## ⏱️ Batch Schedule

| Batch | Records       | Count | Time Est. | Command                                          |
|-------|---------------|-------|-----------|--------------------------------------------------|
| Pilot | 1-10          | 10    | 2 min     | `python3 stagehand-workflow/ets_scraper.py`      |
| 1     | 1-1000        | 1000  | 2h 5m     | `python3 stagehand-workflow/ets_scraper.py --batch 1` |
| 2     | 1001-2000     | 1000  | 2h 5m     | `python3 stagehand-workflow/ets_scraper.py --batch 2` |
| 3     | 2001-3000     | 1000  | 2h 5m     | `python3 stagehand-workflow/ets_scraper.py --batch 3` |
| 4     | 3001-4000     | 1000  | 2h 5m     | `python3 stagehand-workflow/ets_scraper.py --batch 4` |
| 5     | 4001-5000     | 1000  | 2h 5m     | `python3 stagehand-workflow/ets_scraper.py --batch 5` |
| 6     | 5001-6000     | 1000  | 2h 5m     | `python3 stagehand-workflow/ets_scraper.py --batch 6` |
| 7     | 6001-7000     | 1000  | 2h 5m     | `python3 stagehand-workflow/ets_scraper.py --batch 7` |
| 8     | 7001-8000     | 1000  | 2h 5m     | `python3 stagehand-workflow/ets_scraper.py --batch 8` |
| 9     | 8001-9000     | 1000  | 2h 5m     | `python3 stagehand-workflow/ets_scraper.py --batch 9` |
| 10    | 9001-10000    | 1000  | 2h 5m     | `python3 stagehand-workflow/ets_scraper.py --batch 10` |
| 11    | 10001-11000   | 1000  | 2h 5m     | `python3 stagehand-workflow/ets_scraper.py --batch 11` |
| 12    | 11001-12000   | 1000  | 2h 5m     | `python3 stagehand-workflow/ets_scraper.py --batch 12` |
| 13    | 12001-13000   | 1000  | 2h 5m     | `python3 stagehand-workflow/ets_scraper.py --batch 13` |
| 14    | 13001-14000   | 1000  | 2h 5m     | `python3 stagehand-workflow/ets_scraper.py --batch 14` |
| 15    | 14001-15000   | 1000  | 2h 5m     | `python3 stagehand-workflow/ets_scraper.py --batch 15` |
| 16    | 15001-15147   | 147   | 20 min    | `python3 stagehand-workflow/ets_scraper.py --batch 16` |

## 🚀 Quick Start

### 1. Run Pilot (Test)
```bash
python3 stagehand-workflow/ets_scraper.py
```
**Output:** `outputs/toefl_di_programs_fy26_pilot.csv`

### 2. Run Single Batch
```bash
python3 stagehand-workflow/ets_scraper.py --batch 1
```
**Output:** `outputs/toefl_di_programs_fy26_batch_01.csv`

### 3. Run All Batches (Sequential)
```bash
for i in {1..16}; do
    python3 stagehand-workflow/ets_scraper.py --batch $i
done
```
**Time:** ~32 hours  
**Output:** 16 batch CSV files

### 4. Merge All Batches
```bash
python3 stagehand-workflow/merge_batches.py
```
**Output:** `outputs/toefl_di_programs_fy26_with_official.csv`

## 💡 Recommended Strategies

### Strategy 1: Sequential (Safest)
Run batches one at a time overnight:
- **Day 1:** Batches 1-4 (8 hours)
- **Day 2:** Batches 5-8 (8 hours)
- **Day 3:** Batches 9-12 (8 hours)
- **Day 4:** Batches 13-16 (7 hours)
- **Day 5:** Merge batches

### Strategy 2: Parallel (Fastest, if you have resources)
Run multiple batches simultaneously on different machines:
- **Machine 1:** Batches 1-4
- **Machine 2:** Batches 5-8
- **Machine 3:** Batches 9-12
- **Machine 4:** Batches 13-16
- **Total time:** ~8 hours + merge

### Strategy 3: Daily Chunks (Balanced)
Run 2-3 batches per day:
- **Week 1:** Batches 1-10 (5 days)
- **Week 2:** Batches 11-16 (3 days)

## 📁 Output Files

Each batch creates:
- `outputs/toefl_di_programs_fy26_batch_XX.csv` - Batch results
- `outputs/logs/ets_scraper.log` - Execution log (appended)

Final merged file:
- `outputs/toefl_di_programs_fy26_with_official.csv`

## 🔄 Resume After Failure

If a batch fails midway:
1. Check logs: `outputs/logs/ets_scraper.log`
2. Re-run the same batch: `python3 stagehand-workflow/ets_scraper.py --batch X`
3. It will overwrite the partial batch file

## 📊 Progress Tracking

Check progress:
```bash
# Count completed batches
ls outputs/toefl_di_programs_fy26_batch_*.csv | wc -l

# Check last batch completed
ls -t outputs/toefl_di_programs_fy26_batch_*.csv | head -1

# View last 20 lines of log
tail -20 outputs/logs/ets_scraper.log
```

## ⚡ Performance Tips

1. **Run in background:**
   ```bash
   nohup python3 stagehand-workflow/ets_scraper.py --batch 1 &
   ```

2. **Monitor progress:**
   ```bash
   tail -f outputs/logs/ets_scraper.log
   ```

3. **Run overnight:**
   ```bash
   # Run batches 1-4 overnight
   for i in {1..4}; do
       python3 stagehand-workflow/ets_scraper.py --batch $i
   done
   ```

## 🎯 Time Estimates

| Timeframe | Batches | Records | Total Time |
|-----------|---------|---------|------------|
| Morning   | 1-2     | 2,000   | 4h 10m     |
| Afternoon | 3-4     | 2,000   | 4h 10m     |
| Evening   | 5-6     | 2,000   | 4h 10m     |
| Overnight | 7-10    | 4,000   | 8h 20m     |
| Next Day  | 11-14   | 4,000   | 8h 20m     |
| Final     | 15-16   | 1,147   | 2h 25m     |

## ✅ Completion Checklist

- [ ] Pilot run successful (10 records)
- [ ] Batch 1 completed (1,000 records)
- [ ] Batch 2 completed (1,000 records)
- [ ] Batch 3 completed (1,000 records)
- [ ] Batch 4 completed (1,000 records)
- [ ] Batch 5 completed (1,000 records)
- [ ] Batch 6 completed (1,000 records)
- [ ] Batch 7 completed (1,000 records)
- [ ] Batch 8 completed (1,000 records)
- [ ] Batch 9 completed (1,000 records)
- [ ] Batch 10 completed (1,000 records)
- [ ] Batch 11 completed (1,000 records)
- [ ] Batch 12 completed (1,000 records)
- [ ] Batch 13 completed (1,000 records)
- [ ] Batch 14 completed (1,000 records)
- [ ] Batch 15 completed (1,000 records)
- [ ] Batch 16 completed (147 records)
- [ ] All batches merged
- [ ] Final CSV validated

## 🔍 Validation

After merging, validate the final file:
```bash
# Count total records
wc -l outputs/toefl_di_programs_fy26_with_official.csv

# Should show: 15148 (15147 data rows + 1 header)

# Check for successful matches
grep -v "^$" outputs/toefl_di_programs_fy26_with_official.csv | grep -v ",,,$" | wc -l
```

---

**Ready to start?** Run the pilot first to confirm everything works!
```bash
python3 stagehand-workflow/ets_scraper.py
```

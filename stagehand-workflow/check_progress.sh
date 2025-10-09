#!/bin/bash
# Real-time progress checker for ETS scraper batches

# Get batch number from argument (default to 3)
BATCH=${1:-3}

# Calculate record range based on batch number
START=$((($BATCH - 1) * 1000 + 1))
END=$(($BATCH * 1000))

# Build regex pattern for the batch range
if [ $BATCH -eq 1 ]; then
    PATTERN="Processing ([1-9]|[1-9][0-9]|[1-9][0-9]{2}|1000)/"
elif [ $BATCH -eq 16 ]; then
    PATTERN="Processing (1500[1-9]|150[1-9][0-9]|15[1-9][0-9]{2}|15147)/"
else
    # For batches 2-15
    FIRST_DIGIT=${START:0:1}
    SECOND_DIGIT=${START:1:1}

    if [ $BATCH -eq 2 ]; then
        PATTERN="Processing (100[1-9]|10[1-9][0-9]|1[1-9][0-9]{2}|2000)/"
    elif [ $BATCH -eq 3 ]; then
        PATTERN="Processing (200[1-9]|20[1-9][0-9]|2[1-9][0-9]{2}|3000)/"
    elif [ $BATCH -eq 4 ]; then
        PATTERN="Processing (300[1-9]|30[1-9][0-9]|3[1-9][0-9]{2}|4000)/"
    elif [ $BATCH -eq 5 ]; then
        PATTERN="Processing (400[1-9]|40[1-9][0-9]|4[1-9][0-9]{2}|5000)/"
    elif [ $BATCH -eq 6 ]; then
        PATTERN="Processing (500[1-9]|50[1-9][0-9]|5[1-9][0-9]{2}|6000)/"
    elif [ $BATCH -eq 7 ]; then
        PATTERN="Processing (600[1-9]|60[1-9][0-9]|6[1-9][0-9]{2}|7000)/"
    elif [ $BATCH -eq 8 ]; then
        PATTERN="Processing (700[1-9]|70[1-9][0-9]|7[1-9][0-9]{2}|8000)/"
    elif [ $BATCH -eq 9 ]; then
        PATTERN="Processing (800[1-9]|80[1-9][0-9]|8[1-9][0-9]{2}|9000)/"
    elif [ $BATCH -eq 10 ]; then
        PATTERN="Processing (900[1-9]|90[1-9][0-9]|9[1-9][0-9]{2}|10000)/"
    elif [ $BATCH -eq 11 ]; then
        PATTERN="Processing (1000[1-9]|100[1-9][0-9]|10[1-9][0-9]{2}|11000)/"
    elif [ $BATCH -eq 12 ]; then
        PATTERN="Processing (1100[1-9]|110[1-9][0-9]|11[1-9][0-9]{2}|12000)/"
    elif [ $BATCH -eq 13 ]; then
        PATTERN="Processing (1200[1-9]|120[1-9][0-9]|12[1-9][0-9]{2}|13000)/"
    elif [ $BATCH -eq 14 ]; then
        PATTERN="Processing (1300[1-9]|130[1-9][0-9]|13[1-9][0-9]{2}|14000)/"
    elif [ $BATCH -eq 15 ]; then
        PATTERN="Processing (1400[1-9]|140[1-9][0-9]|14[1-9][0-9]{2}|15000)/"
    fi
fi

# Clear screen and show header
clear
echo "=========================================="
echo "ETS Scraper - Batch $BATCH Progress Monitor"
echo "=========================================="
echo "Records: $START - $END"
echo ""

# Get first timestamp for this batch
FIRST_LOG=$(grep -E "Processing $START/" outputs/logs/ets_scraper.log | head -1)
if [ -z "$FIRST_LOG" ]; then
    echo "❌ Batch $BATCH not started yet"
    exit 1
fi

START_TIME=$(echo "$FIRST_LOG" | awk '{print $1, $2}' | sed 's/,//')
START_EPOCH=$(date -j -f "%Y-%m-%d %H:%M:%S" "$START_TIME" +%s 2>/dev/null || date -d "$START_TIME" +%s 2>/dev/null)

# Get current count
CURRENT_COUNT=$(grep "Processing" outputs/logs/ets_scraper.log | grep -E "$PATTERN" | wc -l | tr -d ' ')
TOTAL=1000
PERCENTAGE=$((CURRENT_COUNT * 100 / TOTAL))

# Calculate time
CURRENT_EPOCH=$(date +%s)
ELAPSED_SECONDS=$((CURRENT_EPOCH - START_EPOCH))
ELAPSED_MINUTES=$((ELAPSED_SECONDS / 60))
ELAPSED_HOURS=$((ELAPSED_MINUTES / 60))
ELAPSED_MIN_REMAINDER=$((ELAPSED_MINUTES % 60))

# Calculate pace and ETA
if [ $CURRENT_COUNT -gt 0 ]; then
    SECONDS_PER_RECORD=$((ELAPSED_SECONDS / CURRENT_COUNT))
    REMAINING_RECORDS=$((TOTAL - CURRENT_COUNT))
    ETA_SECONDS=$((REMAINING_RECORDS * SECONDS_PER_RECORD))
    ETA_MINUTES=$((ETA_SECONDS / 60))
    ETA_HOURS=$((ETA_MINUTES / 60))
    ETA_MIN_REMAINDER=$((ETA_MINUTES % 60))
else
    SECONDS_PER_RECORD=0
    ETA_HOURS=0
    ETA_MIN_REMAINDER=0
fi

# Success rate for this batch
SUCCESS_COUNT=$(grep -c "Success: Found" outputs/logs/ets_scraper.log || echo 0)
FAILED_COUNT=$(grep -c "Failed to scrape" outputs/logs/ets_scraper.log || echo 0)

# Progress bar
BAR_WIDTH=50
FILLED=$((PERCENTAGE * BAR_WIDTH / 100))
EMPTY=$((BAR_WIDTH - FILLED))
BAR=$(printf "█%.0s" $(seq 1 $FILLED))$(printf "░%.0s" $(seq 1 $EMPTY))

# Display stats
echo "📊 Progress:"
echo "   [$BAR] $PERCENTAGE%"
echo "   $CURRENT_COUNT / $TOTAL records"
echo ""
echo "⏱️  Time:"
echo "   Elapsed: ${ELAPSED_HOURS}h ${ELAPSED_MIN_REMAINDER}m"
echo "   Remaining: ~${ETA_HOURS}h ${ETA_MIN_REMAINDER}m"
echo "   Pace: ${SECONDS_PER_RECORD}s per record"
echo ""
echo "✅ Success Rate (All Batches):"
echo "   Successful: $SUCCESS_COUNT"
echo "   Failed: $FAILED_COUNT"
echo ""
echo "🔄 Last 3 records:"
grep "Processing" outputs/logs/ets_scraper.log | grep -E "$PATTERN" | tail -3 | while read line; do
    echo "   $line"
done
echo ""
echo "=========================================="
echo "Press Ctrl+C to exit"
echo "Refreshing in 10 seconds..."
echo "=========================================="

#!/bin/bash

echo "🧪 Running Quiz State Machine Tests"
echo "=================================="

# Run unit tests
echo "📋 Unit Tests:"
node tests/quiz-state-machine.test.js

echo ""
echo "✅ All tests completed!"
echo ""
echo "🌐 To test the live application:"
echo "1. Start the server: source venv/bin/activate && uvicorn main:app --host 127.0.0.1 --port 8000 --reload"
echo "2. Open: http://127.0.0.1:8000/static/index.html"
echo "3. Test the quiz flow, especially:"
echo "   - Select 'Yes, I have specific universities' → Enter universities → Should advance to timeline"
echo "   - Enter location in Question 5 → Should advance to contact form"
echo "   - Complete all steps → Should show results"
#!/bin/bash

echo "🚀 News Curator AI - Quick Start Check"
echo "========================================"
echo ""

# Check Python
echo "📦 Checking Python..."
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version)
    echo "✅ Python found: $PYTHON_VERSION"
else
    echo "❌ Python 3 not found. Please install Python 3.8+"
    exit 1
fi

# Check if dependencies are installed
echo ""
echo "📦 Checking Python dependencies..."
if python3 -c "import streamlit, pymongo, neo4j, sentence_transformers" 2>/dev/null; then
    echo "✅ Core dependencies installed"
else
    echo "⚠️  Some dependencies missing. Run: pip install -r requirements.txt"
    echo "   (This will take a few minutes to download ML models)"
fi

# Check MongoDB
echo ""
echo "🗄️  Checking MongoDB..."
if command -v mongod &> /dev/null || pgrep -x mongod &> /dev/null; then
    echo "✅ MongoDB found or running"
elif lsof -i :27017 &> /dev/null; then
    echo "✅ MongoDB appears to be running on port 27017"
else
    echo "❌ MongoDB not found or not running"
    echo "   Install: brew install mongodb-community"
    echo "   Start:   brew services start mongodb-community"
fi

# Check Neo4j
echo ""
echo "🕸️  Checking Neo4j..."
if command -v neo4j &> /dev/null || pgrep -x neo4j &> /dev/null; then
    echo "✅ Neo4j found or running"
elif lsof -i :7687 &> /dev/null; then
    echo "✅ Neo4j appears to be running on port 7687"
else
    echo "❌ Neo4j not found or not running"
    echo "   Install: brew install neo4j"
    echo "   Start:   neo4j start"
    echo "   Or download from: https://neo4j.com/download/"
fi

echo ""
echo "========================================"
echo ""
echo "📋 Next Steps:"
echo ""
echo "1. Install dependencies:"
echo "   pip install -r requirements.txt"
echo ""
echo "2. Start MongoDB:"
echo "   brew services start mongodb-community"
echo ""
echo "3. Start Neo4j:"
echo "   neo4j start"
echo "   (Then set password at http://localhost:7474)"
echo ""
echo "4. Update Neo4j password in UI_runner_pipelines.py (line 19)"
echo "   if different from 'PWD'"
echo ""
echo "5. Run the app:"
echo "   streamlit run UI_runner_pipelines.py"
echo ""
echo "📖 Full setup guide: See SETUP_GUIDE.md"
echo ""

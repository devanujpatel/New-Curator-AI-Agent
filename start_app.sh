#!/bin/bash

# Script to check and start required services, then run the app

echo "🚀 Starting News Curator AI..."
echo ""

# Check MongoDB
echo "📦 Checking MongoDB..."
if lsof -i :27017 &> /dev/null; then
    echo "✅ MongoDB is running"
else
    echo "⚠️  MongoDB not running. Starting..."
    if command -v brew &> /dev/null; then
        brew services start mongodb-community 2>/dev/null || {
            echo "❌ Failed to start MongoDB. Please start manually:"
            echo "   brew services start mongodb-community"
            echo "   OR: mongod --config /usr/local/etc/mongod.conf"
            exit 1
        }
        sleep 2
        echo "✅ MongoDB started"
    else
        echo "❌ MongoDB not running and brew not found."
        echo "   Please start MongoDB manually and try again."
        exit 1
    fi
fi

# Check Neo4j
echo ""
echo "🕸️  Checking Neo4j..."
if lsof -i :7687 &> /dev/null; then
    echo "✅ Neo4j is running"
else
    echo "⚠️  Neo4j not running. Starting..."
    if command -v neo4j &> /dev/null; then
        neo4j start 2>/dev/null || {
            echo "❌ Failed to start Neo4j. Please start manually:"
            echo "   neo4j start"
            exit 1
        }
        sleep 3
        echo "✅ Neo4j started"
    else
        echo "❌ Neo4j not running and neo4j command not found."
        echo "   Please start Neo4j manually: neo4j start"
        exit 1
    fi
fi

# Check Python dependencies
echo ""
echo "🐍 Checking Python dependencies..."
if python3 -c "import streamlit, pymongo, neo4j" 2>/dev/null; then
    echo "✅ Python dependencies installed"
else
    echo "❌ Missing Python dependencies. Installing..."
    pip install -r requirements.txt || {
        echo "❌ Failed to install dependencies"
        exit 1
    }
fi

# Run the app
echo ""
echo "🎯 Starting Streamlit app..."
echo "   (Press Ctrl+C to stop)"
echo ""
streamlit run UI_runner_pipelines.py

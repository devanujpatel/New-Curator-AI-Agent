# Setup Guide: News Curator AI Agent

## Prerequisites

1. **Python 3.8+** (you have 3.13.2 ✓)
2. **MongoDB** - Running locally on port 27017
3. **Neo4j** - Running locally on port 7687
4. **NewsAPI Key** - Get one from https://newsapi.org/ (free tier available)

## Step 1: Install Python Dependencies

```bash
cd /Users/siddhjain/work/newsproject/New-Curator-AI-Agent
pip install -r requirements.txt
```

**Note:** This will download large ML models (GLiNER, sentence-transformers, etc.) on first run, so it may take a few minutes.

## Step 2: Start MongoDB

**On macOS (using Homebrew):**
```bash
# Install MongoDB if not already installed
brew tap mongodb/brew
brew install mongodb-community

# Start MongoDB service
brew services start mongodb-community
```

**Or run manually:**
```bash
mongod --config /usr/local/etc/mongod.conf
```

**Verify MongoDB is running:**
```bash
mongosh
# Should connect successfully
```

## Step 3: Start Neo4j

**On macOS (using Homebrew):**
```bash
# Install Neo4j if not already installed
brew install neo4j

# Start Neo4j service
neo4j start
```

**Or download from:** https://neo4j.com/download/

**Set Neo4j password:**
- Default username: `neo4j`
- Default password in code: `PWD` (you may want to change this)
- First time setup: Neo4j will prompt you to change password when you access http://localhost:7474

**Verify Neo4j is running:**
- Open browser: http://localhost:7474
- Login with username: `neo4j` and password: `PWD` (or your custom password)

## Step 4: Configure API Keys (Optional)

The NewsAPI key is currently hardcoded in `news_data/fetcher/newsapi.py` (line 6).

**To use your own key:**
1. Get a free key from https://newsapi.org/
2. Edit `news_data/fetcher/newsapi.py` and replace the `API_KEY` value

## Step 5: Update Neo4j Connection (If Needed)

If your Neo4j password is different from `PWD`, edit `UI_runner_pipelines.py` line 19:

```python
graph_handler = graph_handler_module.Neo4jGraphHandler(
    "neo4j://127.0.0.1:7687", 
    "neo4j", 
    "YOUR_PASSWORD_HERE",  # Change this
    "aura-articles-labelled-2"
)
```

## Step 6: Run the Application

**Option A: Full UI (Recommended)**
```bash
streamlit run UI_runner_pipelines.py
```

This will:
- Open your browser automatically
- Fetch articles from NewsAPI (if none exist for today)
- Display ranked articles with scores
- Allow you to like/dislike articles and add notes

**Option B: Simple Test Script**
```bash
python news_data/runner.py
```

This will:
- Fetch articles and rank them
- Print top 10 articles to console
- **Note:** This uses an older ranking system, not the full pipeline

## Troubleshooting

### MongoDB Connection Error
- Make sure MongoDB is running: `brew services list | grep mongodb`
- Check if port 27017 is in use: `lsof -i :27017`

### Neo4j Connection Error
- Make sure Neo4j is running: `neo4j status`
- Check if port 7687 is accessible: `lsof -i :7687`
- Verify password matches in `UI_runner_pipelines.py`

### Import Errors
- Make sure you're in the project root directory
- Try: `export PYTHONPATH="${PYTHONPATH}:$(pwd)"`

### Model Download Issues
- First run will download ~500MB of ML models
- Ensure you have internet connection
- Models are cached in `~/.cache/huggingface/` and `~/.cache/torch/`

### No Articles Showing
- Check NewsAPI key is valid
- Check MongoDB has articles: `mongosh AURA` then `db.all_articles_layered.find().count()`
- Try clicking "Delete and refetch today articles" button in UI

## First Run Expectations

1. **First time:** Will take 2-5 minutes to:
   - Download ML models (GLiNER, sentence-transformers, zero-shot classifier)
   - Fetch articles from NewsAPI
   - Generate embeddings for all articles
   - Extract entities and themes
   - Build graph connections in Neo4j
   - Score and rank articles

2. **Subsequent runs:** Will be much faster (10-30 seconds) as it reuses today's articles from MongoDB

3. **After feedback:** The system learns from your likes/dislikes and improves recommendations over time

## Database Structure

**MongoDB (`AURA` database, `all_articles_layered` collection):**
- Stores article documents with embeddings, scores, feedback
- One document per article

**Neo4j (`aura-articles-labelled-2` database):**
- Article nodes with embeddings
- Entity and Theme nodes
- Relationships: SIMILAR_TO, MENTIONS_ENTITY, HAS_THEME

# How to Run the News Curator

## Quick Answer: What Needs to Run?

**YES, you need MongoDB and Neo4j running every time** you want to use the app. They store your articles and graph data.

---

## One-Time Setup (Do This Once)

### 1. Install Python Dependencies
```bash
cd /Users/siddhjain/work/newsproject/New-Curator-AI-Agent
pip install -r requirements.txt
```
⏱️ Takes 5-10 minutes (downloads ML models)

### 2. Install & Start MongoDB (One-Time Setup)
```bash
# Install MongoDB
brew tap mongodb/brew
brew install mongodb-community

# Start MongoDB (will auto-start on boot)
brew services start mongodb-community
```

### 3. Install & Start Neo4j (One-Time Setup)
```bash
# Install Neo4j
brew install neo4j

# Start Neo4j (will auto-start on boot)
neo4j start
```

**First time only:** Set password at http://localhost:7474
- Default username: `neo4j`
- Set your password (remember it!)

### 4. Update Neo4j Password in Code
Edit `ui/config.py` line 19:
```python
"password": "YOUR_NEO4J_PASSWORD_HERE",  # Change from "mypassword123"
```

---

## Daily Use (Every Time You Want to Run)

### Option 1: Auto-Start Services (Recommended)

If you set up MongoDB and Neo4j with `brew services start`, they **automatically start when your computer boots**. You don't need to manually start them each time.

**Just run:**
```bash
streamlit run UI_runner_pipelines.py
```

### Option 2: Manual Start (If Services Aren't Auto-Starting)

**Step 1: Start MongoDB**
```bash
brew services start mongodb-community
# OR if not using brew services:
mongod --config /usr/local/etc/mongod.conf
```

**Step 2: Start Neo4j**
```bash
neo4j start
```

**Step 3: Run the App**
```bash
streamlit run UI_runner_pipelines.py
```

---

## Check If Services Are Running

**Quick check:**
```bash
# Check MongoDB
lsof -i :27017

# Check Neo4j
lsof -i :7687
```

**Or use the helper script:**
```bash
./quick_start.sh
```

---

## What Each Service Does

- **MongoDB** (port 27017): Stores article data, embeddings, scores, your feedback
- **Neo4j** (port 7687): Stores article relationships, entities, themes, graph connections
- **Streamlit**: The web UI you interact with

**All three must be running** for the app to work.

---

## Troubleshooting

### "Connection refused" Error

**MongoDB not running:**
```bash
brew services start mongodb-community
# OR
mongod --config /usr/local/etc/mongod.conf
```

**Neo4j not running:**
```bash
neo4j start
# Check status: neo4j status
```

### Wrong Password Error

Edit `ui/config.py` and update the Neo4j password to match what you set.

### Services Keep Stopping

Make them auto-start:
```bash
brew services start mongodb-community
# Neo4j auto-starts if installed via brew
```

---

## Summary

**One-time setup:**
1. `pip install -r requirements.txt`
2. Install & start MongoDB & Neo4j
3. Update password in `ui/config.py`

**Every time you run:**
1. Make sure MongoDB & Neo4j are running (check with `lsof -i :27017` and `lsof -i :7687`)
2. `streamlit run UI_runner_pipelines.py`

**Pro tip:** Use `brew services start` to make them auto-start on boot, then you only need to run the Streamlit command!

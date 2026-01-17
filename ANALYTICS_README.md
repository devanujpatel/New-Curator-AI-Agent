# Analytics Layer Documentation

## Overview

An analytics layer has been added to track function performance across the news curator system. This tracks execution times, number of operations, and other metadata for key functions.

## How It Works

### Analytics File

All performance data is stored in `analytics_performance.json` in the project root. This file is automatically created and updated each time a tracked function runs.

### JSON Structure

Each function tracked has the following structure:

```json
{
  "function_name": {
    "total_runs": 10,
    "total_time": 45.23,
    "average_time": 4.523,
    "min_time": 2.1,
    "max_time": 8.5,
    "last_run": "2026-01-13T15:30:00",
    "last_metadata": {
      "articles_fetched": 50,
      "categories": ["business"]
    },
    "all_runs": [
      {
        "time": 4.5,
        "timestamp": "2026-01-13T15:30:00",
        "metadata": {"articles_fetched": 50}
      }
    ]
  }
}
```

## Tracked Functions

The following functions are now tracked:

1. **`get_articles`** - Main article fetching pipeline
   - Tracks: articles fetched, processed, filtered, source (database vs API)
   - Location: `news_data/aura_pipelines/main_daily_fetcher.py`

2. **`fetch_newsapi_articles`** - NewsAPI article fetching
   - Tracks: number of articles fetched, categories
   - Location: `news_data/fetcher/newsapi.py`

3. **`embedder.get_article_embedding`** - Article embedding generation
   - Tracks: embedding vector length
   - Location: `news_data/ranker/embedder.py`

4. **`extract_entities_gliner`** - Entity extraction using GLiNER
   - Tracks: entities found, text length
   - Location: `news_data/entity_recognition.py`

5. **`detect_themes_zeroshot`** - Theme detection
   - Tracks: themes found, input length
   - Location: `news_data/theme_detector.py`

6. **`graph_handler.add_article_node`** - Neo4j graph node creation
   - Tracks: entities count, themes count, similarity edges created
   - Location: `news_data/ranker/graph_handler.py`

7. **`articles_db.bulk_add_articles`** - MongoDB bulk insert
   - Tracks: articles count, articles inserted
   - Location: `news_data/db/articles.py`

## Usage

### Automatic Tracking

All functions are automatically tracked when called. No code changes needed in your application code.

### Viewing Analytics

**Option 1: Read the JSON file directly**
```bash
cat analytics_performance.json
```

**Option 2: Use Python to query**
```python
from news_data.analytics import get_performance_stats

# Get all stats
all_stats = get_performance_stats()

# Get specific function stats
article_stats = get_performance_stats("get_articles")
print(f"Average time: {article_stats['average_time']:.2f}s")
print(f"Total runs: {article_stats['total_runs']}")
```

### Console Output

Each function call also logs to console:
```
[ANALYTICS] get_articles: 45.230s | articles_fetched=50, source=api
[ANALYTICS] fetch_newsapi_articles: 2.150s | articles_fetched=50
[ANALYTICS] extract_entities_gliner: 0.450s | entities_found=5, text_length=250
```

## Adding New Function Tracking

### Method 1: Using Decorator (Recommended)

```python
from news_data.analytics import track_performance

@track_performance(
    metadata_extractor=lambda result: {"items_processed": len(result)}
)
def my_function():
    # Your code here
    return result
```

### Method 2: Manual Tracking

```python
import time
from news_data.analytics import track_function_call

def my_function():
    start_time = time.time()
    
    # Your code here
    result = do_something()
    
    execution_time = time.time() - start_time
    track_function_call(
        "my_function",
        execution_time,
        {"items_processed": len(result), "status": "success"}
    )
    
    return result
```

## Analytics File Location

The analytics file is stored at:
- **Path**: `analytics_performance.json` (project root)
- **Format**: JSON
- **Auto-created**: Yes (on first function call)

## Example Analytics Output

After running the app a few times, you might see:

```json
{
  "get_articles": {
    "total_runs": 5,
    "total_time": 125.45,
    "average_time": 25.09,
    "min_time": 18.2,
    "max_time": 35.8,
    "last_run": "2026-01-13T15:30:00",
    "last_metadata": {
      "articles_fetched": 50,
      "articles_processed": 50,
      "articles_final": 35,
      "articles_filtered": 15,
      "source": "api",
      "categories": ["business"]
    }
  },
  "fetch_newsapi_articles": {
    "total_runs": 5,
    "total_time": 12.5,
    "average_time": 2.5,
    "min_time": 2.1,
    "max_time": 3.2,
    "last_run": "2026-01-13T15:30:00",
    "last_metadata": {
      "articles_fetched": 50
    }
  }
}
```

## Performance Insights

Use the analytics to:

1. **Identify bottlenecks**: Functions with high `average_time`
2. **Track trends**: Compare `min_time` vs `max_time` for variability
3. **Monitor throughput**: `articles_fetched` / `average_time` = articles per second
4. **Debug issues**: Check `last_metadata` for context on slow runs

## Notes

- The analytics file grows over time but keeps only the last 100 individual runs per function
- All times are in seconds
- Metadata is function-specific and varies by what's useful to track
- The system is non-intrusive - if analytics fails, your app continues normally

"""
Session state management for the News Curator Dashboard.
"""

import streamlit as st
from news_data.aura_pipelines import main_daily_fetcher
from ui.config import DEFAULT_FETCH_CONFIG
from ui.services import get_services


def initialize_session_state():
    """Initialize all required session state variables."""
    if "note_state" not in st.session_state:
        st.session_state.note_state = {}
    
    if "ranked_articles_dict" not in st.session_state:
        services = get_services()
        inputs = DEFAULT_FETCH_CONFIG.copy()
        ranked_articles_dict = main_daily_fetcher.get_articles(
            inputs, 
            services.articles_db, 
            services.embedder, 
            services.graph_handler
        )
        print(f"[INFO]: fetched {len(ranked_articles_dict)} articles")
        st.session_state.ranked_articles_dict = ranked_articles_dict
        st.session_state.current_page = 1
        st.session_state.notes = {}


def get_current_page_articles(articles_per_page: int) -> list:
    """Get the list of article IDs for the current page."""
    ranked_articles = st.session_state.ranked_articles_dict
    current_page = st.session_state.current_page
    
    start_idx = (current_page - 1) * articles_per_page
    end_idx = start_idx + articles_per_page
    article_ids = list(ranked_articles.keys())[start_idx:end_idx]
    
    return article_ids


def get_total_pages(articles_per_page: int) -> int:
    """Calculate the total number of pages."""
    total_articles = len(st.session_state.ranked_articles_dict)
    return (total_articles - 1) // articles_per_page + 1

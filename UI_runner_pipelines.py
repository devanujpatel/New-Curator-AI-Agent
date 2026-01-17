import sys
import os

# Add project root to path for imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import streamlit as st
from ui.config import ARTICLES_PER_PAGE
from ui.session_state import initialize_session_state, get_current_page_articles, get_total_pages
from ui.components.article_card import render_articles_grid
from ui.components.pagination import render_pagination_controls

# Initialize session state and fetch articles if needed
initialize_session_state()

# Page title
st.markdown("<h1 style='text-align: center;'>AI-Curated News Dashboard</h1>", unsafe_allow_html=True)

# Get articles for current page
article_ids = get_current_page_articles(ARTICLES_PER_PAGE)
total_pages = get_total_pages(ARTICLES_PER_PAGE)

# Display articles grid
render_articles_grid(article_ids, st.session_state.ranked_articles_dict)

# Display pagination controls
render_pagination_controls(total_pages)

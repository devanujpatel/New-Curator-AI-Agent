"""
Pagination controls for the article list.
"""

import streamlit as st
from streamlit_js_eval import streamlit_js_eval
from news_data.aura_pipelines import delete_articles
from ui.services import get_services


def render_pagination_controls(total_pages: int):
    """Render pagination controls and delete/refetch button."""
    st.write("")  # Empty line for spacing
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    # Previous button
    with col1:
        if st.button("⬅ Prev") and st.session_state.current_page > 1:
            st.session_state.current_page -= 1
    
    # Page info and delete button
    with col2:
        col1_end, col2_end, col3_end = st.columns([1, 2, 1])
        
        with col2_end:
            st.write(f"Page {st.session_state.current_page} of {total_pages}")
        
        if st.button("Delete and refetch today articles"):
            services = get_services()
            delete_articles.delete_today_articles(
                services.articles_db,
                services.graph_handler,
                st.session_state.ranked_articles_dict.keys()
            )
            streamlit_js_eval(js_expressions="parent.window.location.reload()")
    
    # Next button
    with col3:
        if st.button("Next ➡") and st.session_state.current_page < total_pages:
            st.session_state.current_page += 1

"""
Article card rendering component.
"""

import streamlit as st
from ui.components.feedback import render_feedback_buttons, render_note_editor
from ui.services import get_services


def render_article_card(article_id: str, article: dict):
    """Render a single article card with all its components."""
    # Title + Category
    st.subheader(article["title"])
    st.caption(article.get("category", ""))
    
    # Scores (inline, tiny font)
    scores_text = (
        f"Interest: {round(article.get('interest_score', 0))} | "
        f"Similarity: {round(article.get('liking_score', 0))} | "
        f"Graph: {round(article.get('graph_score', 0))} | "
        f"🏆 {round(article.get('final_score', 0))}"
    )
    st.caption(scores_text)
    
    # Description + Link
    st.write(article.get("description", ""))
    st.markdown(f"[Read more]({article['url']})")
    
    # Entities (inline chips)
    if article.get("entities"):
        st.markdown("**Entities:**")
        ent_cols = st.columns(min(len(article["entities"]), 3))
        for idx, entity in enumerate(article["entities"]):
            with ent_cols[idx % 3]:
                if st.button(
                    entity[0],
                    key=f"{article_id}-ent-{idx}-{entity[0]}",
                    use_container_width=True
                ):
                    services = get_services()
                    graph_handler = services.graph_handler
                    st.session_state.ranked_articles_dict = graph_handler.find_similar_articles_by_entity(
                        article_id, entity[0]
                    )
                    st.session_state.current_page = 1
                    st.rerun()
    
    # Themes (inline chips)
    if article.get("themes"):
        st.markdown("**Themes:**", help="Detected themes")
        th_cols = st.columns(min(len(article["themes"]), 3))
        for idx, theme in enumerate(article["themes"]):
            with th_cols[idx % 3]:
                if st.button(
                    theme[0],
                    key=f"{article_id}-theme-{idx}-{theme[0]}",
                    use_container_width=True
                ):
                    services = get_services()
                    graph_handler = services.graph_handler
                    st.session_state.ranked_articles_dict = graph_handler.find_similar_articles_by_theme(
                        article_id, theme[0]
                    )
                    st.session_state.current_page = 1
                    st.rerun()
    
    # Feedback buttons and note editor
    render_feedback_buttons(article_id, article)
    render_note_editor(article_id, article)
    
    st.write("")  # Empty line for spacing


def render_articles_grid(article_ids: list, ranked_articles_dict: dict):
    """Render the grid of article cards."""
    # Add CSS for article card borders - style column containers
    st.markdown(
        """
        <style>
        div[data-testid="column"] > div[data-testid="stVerticalBlock"] > div {
            border: 1px solid #e0e0e0 !important;
            border-radius: 8px !important;
            padding: 1rem !important;
            margin-bottom: 1rem !important;
            background-color: #fafafa !important;
        }
        </style>
        """,
        unsafe_allow_html=True
    )
    
    cols = st.columns(2, gap="large")
    
    for idx, article_id in enumerate(article_ids):
        article = ranked_articles_dict[article_id]
        with cols[idx % 2]:
            render_article_card(article_id, article)

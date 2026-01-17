"""
Feedback and note components for articles.
"""

import streamlit as st
from news_data.aura_pipelines import update_feedbacks
from ui.config import REACTION_OPTIONS
from ui.services import get_services


def render_feedback_buttons(article_id: str, article: dict):
    """Render feedback reaction buttons and note button."""
    services = get_services()
    feedback_db = services.feedback_db
    graph_handler = services.graph_handler
    
    c1, c2, c3, c4 = st.columns([1, 1, 1, 2])
    
    # Reaction buttons
    for icon, label in REACTION_OPTIONS:
        with {"love": c1, "like": c2, "dislike": c3}[label]:
            is_selected = article.get("reaction") == label
            if st.button(
                icon,
                key=f"{article_id}_{label}{'_sel' if is_selected else ''}",
                type="primary" if is_selected else "secondary"
            ):
                update_feedbacks.update_reaction(
                    article["url"],
                    "skipped" if is_selected else label,
                    feedback_db,
                    graph_handler,
                )
                article["reaction"] = "skipped" if is_selected else label
                st.rerun()
    
    # Note button
    with c4:
        is_noted = article.get("note") != "skipped"
        if st.button(
            "📝 Note",
            key=f"note_btn_{article_id}",
            type="primary" if is_noted else "secondary"
        ):
            st.session_state.note_state[article_id] = True


def render_note_editor(article_id: str, article: dict):
    """Render the note editor if it's active."""
    if st.session_state.note_state.get(article_id, False):
        services = get_services()
        feedback_db = services.feedback_db
        
        note = article.get("note", "") if article.get("note") != "skipped" else ""
        note_text = st.text_area("Note:", value=note, key=f"note_text_{article_id}")
        
        if st.button("💾 Save", key=f"save_note_{article_id}"):
            st.session_state.note_state[article_id] = False
            article["note"] = note_text
            update_feedbacks.update_note(article["url"], note_text, feedback_db)
            st.rerun()

import streamlit as st

from src.config import GOOGLE_FORM_URL, KOBO_FORM_URL
from src.style import footer, page_header, section, step

page_header("📝", "Evaluate the App",
            "Your opinion helps us improve the app. The same evaluation form is available on two platforms: "
            "choose the one you prefer.")

forms = [
    ("KoboToolbox", "🧩", KOBO_FORM_URL, "ic-blue",
     "Smart form with conditional questions and an automatic satisfaction level."),
    ("Google Forms", "📋", GOOGLE_FORM_URL, "ic-orange",
     "Quick and simple form, easy to fill on a computer, tablet or phone."),
]
cols = st.columns(2)
for col, (name, icon, url, color, text) in zip(cols, forms):
    with col:
        with st.container(border=True, height=265):
            st.markdown(f'<div class="ic {color}" style="width:52px;height:52px;border-radius:14px;display:flex;'
                        f'align-items:center;justify-content:center;font-size:26px">{icon}</div>', unsafe_allow_html=True)
            st.markdown(f"### {name}")
            st.caption(text)
            st.markdown("⏱️ 5 to 10 minutes  ·  29 questions  ·  6 sections")
            if url:
                st.link_button(f"Open the {name} form", url, type="primary", icon=":material/open_in_new:",
                               width="stretch")
            else:
                st.button(f"{name} form: link coming soon", disabled=True, width="stretch", key=name)

section("What the form asks")
left, right = st.columns(2)
with left:
    step(1, "About you", "Evaluation date, your role and how you accessed the app.")
    step(2, "First impression and interface", "Design, navigation, labels, loading speed, your device.")
    step(3, "Features and performance", "The features you tested, their usefulness, ease of use and accuracy.")
with right:
    step(4, "Problems encountered", "Errors or bugs you met, if any, and their description.")
    step(5, "Overall satisfaction", "Your rating from 0 to 10, recommendation and intention to use the app again.")
    step(6, "Suggestions for improvement", "Strengths, improvements and features you would like to see added.")

footer()

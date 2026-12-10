import streamlit as st

from src.config import GOOGLE_FORM_URL, KOBO_FORM_URL
from src.style import footer, page_header, section, step

page_header("", "Evaluate the App",
            "Your opinion helps us improve the app. The same evaluation form is available on two platforms: "
            "choose the one you prefer.")

forms = [
    ("KoboToolbox", "", KOBO_FORM_URL, "ic-blue",
     "Smart form with conditional questions and an automatic satisfaction level."),
    ("Google Forms", "", GOOGLE_FORM_URL, "ic-orange",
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
            if url:
                st.link_button(f"Open the {name} form", url, type="primary", icon=":material/open_in_new:",
                               width="stretch")
            else:
                st.button(f"{name} form: link coming soon", disabled=True, width="stretch", key=name)


footer()

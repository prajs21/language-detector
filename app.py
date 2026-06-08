import streamlit as st
from detector import detect_language

st.set_page_config(page_title="Language Detector", page_icon="🌍", layout="centered")

st.title("🌍 Language Detector")
st.markdown("Type or paste any text — detects 55+ languages instantly.")

st.markdown("---")

text = st.text_area("Enter your text here", placeholder="Type anything in any language...", height=150)

SAMPLE_TEXTS = {
    "Hindi 🇮🇳": "Mujhe cricket aur biryani bahut pasand hai",
    "French 🇫🇷": "Bonjour, comment allez-vous aujourd'hui?",
    "Japanese 🇯🇵": "これは日本語のテキストです",
    "Arabic 🇸🇦": "هذا النص مكتوب باللغة العربية",
    "Spanish 🇪🇸": "Me gusta mucho la música latina",
}

st.markdown("**Try a sample:**")
cols = st.columns(len(SAMPLE_TEXTS))
for col, (label, sample) in zip(cols, SAMPLE_TEXTS.items()):
    if col.button(label):
        st.session_state["sample"] = sample
        st.rerun()

if "sample" in st.session_state:
    text = st.session_state["sample"]

if st.button("🔍 Detect Language", type="primary", use_container_width=True):
    if not text.strip():
        st.warning("Please enter some text first.")
    else:
        with st.spinner("Detecting..."):
            result, error = detect_language(text)

        if error:
            st.error(error)
        else:
            st.markdown("---")

            col1, col2, col3 = st.columns(3)
            col1.metric("Language", f"{result['emoji']} {result['lang_name']}")
            col2.metric("Code", result['lang_code'])
            col3.metric("Confidence", f"{result['confidence']}%")

            st.progress(result['confidence'] / 100)

            if result['alternatives']:
                st.markdown("**Other possibilities:**")
                for alt in result['alternatives']:
                    st.markdown(f"- {alt['name']}: `{alt['confidence']}%`")

st.markdown("---")
st.caption("Built with Python · langdetect · Streamlit | NLP Project")

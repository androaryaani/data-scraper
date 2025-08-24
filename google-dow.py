import streamlit as st
import requests
from datetime import datetime

# Set up Streamlit UI with custom CSS
st.set_page_config(
    page_title="Website Data Downloader", 
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Custom CSS for white background and black text
st.markdown("""
<style>
    /* Hide navigation bar */
    .css-1jc7ptx, .e1ewe7hr3, .viewerBadge_container__1QSob,
    .styles_viewerBadge__1yB5_, .viewerBadge_link__1S137,
    .viewerBadge_text__1JaDK {
        display: none !important;
    }
    
    /* Main app background */
    .stApp {
        background-color: white !important;
    }
    
    /* All containers and divs */
    .main .block-container, .stContainer, div[data-testid="stVerticalBlock"],
    div[data-testid="stHorizontalBlock"], .element-container,
    .stSelectbox, .stTextInput, .stButton, .stTextArea,
    .stCode, .stJson, .stSuccess, .stError, .stSpinner {
        background-color: white !important;
        color: black !important;
        border-color: black !important;
    }
    
    /* Input fields */
    .stTextInput > div > div > input,
    .stSelectbox > div > div > select,
    .stTextArea > div > div > textarea {
        background-color: white !important;
        color: black !important;
        border: 1px solid black !important;
    }
    
    /* Selectbox dropdown options */
    .stSelectbox > div > div > div,
    .stSelectbox [data-baseweb="select"] > div,
    .stSelectbox [data-baseweb="select"] [role="listbox"],
    .stSelectbox [data-baseweb="select"] [role="option"] {
        background-color: white !important;
        color: black !important;
    }
    
    /* Selectbox dropdown menu */
    .stSelectbox [data-baseweb="popover"] > div {
        background-color: white !important;
        border: 1px solid black !important;
    }
    
    /* Buttons */
    .stButton > button {
        background-color: white !important;
        color: black !important;
        border: 1px solid black !important;
    }
    
    .stButton > button:hover {
        background-color: #f0f0f0 !important;
        color: black !important;
        border: 1px solid black !important;
    }
    
    /* Download buttons */
    .stDownloadButton > button {
        background-color: white !important;
        color: black !important;
        border: 1px solid black !important;
    }
    
    /* Text elements */
    h1, h2, h3, h4, h5, h6, p, span, div, label {
        color: black !important;
    }
    
    /* Code blocks */
    .stCode > div {
        background-color: white !important;
        color: black !important;
        border: 1px solid black !important;
    }
    
    /* Code text inside code blocks */
    .stCode pre, .stCode code {
        background-color: white !important;
        color: black !important;
    }
    
    /* JSON display */
    .stJson {
        background-color: white !important;
        color: black !important;
        border: 1px solid black !important;
    }
    
    /* Text area for preview */
    .stTextArea > div > div > textarea {
        background-color: white !important;
        color: black !important;
        border: 1px solid black !important;
    }
    
    /* Success/Error messages */
    .stSuccess, .stError {
        background-color: white !important;
        color: black !important;
        border: 1px solid black !important;
    }
    
    /* Sidebar (if any) */
    .css-1d391kg {
        background-color: white !important;
    }
    
    /* Remove Streamlit menu */
    #MainMenu {visibility: hidden;}
    
    /* Remove footer */
    footer {visibility: hidden;}
    
    /* Remove header */
    header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

st.title("🌐 Website Data Downloader")
st.markdown("Enter a URL, choose a format, and download the content.")

# Input fields
url = st.text_input("🔗 Enter Website URL", "https://example.com")

format_option = st.selectbox("💾 Select Download Format", ["txt", "html", "json"])

def download_website_data(url, format_choice):
    try:
        response = requests.get(url, timeout=10)
        if response.status_code != 200:
            return None, f"❌ Failed to fetch data. Status code: {response.status_code}"

        content = response.text
        filename = f"website_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.{format_choice}"

        # Format-specific handling
        if format_choice == "txt":
            data = content
        elif format_choice == "html":
            data = content
        elif format_choice == "json":
            try:
                data = response.json()
            except Exception:
                return None, "❌ The response is not valid JSON."
        else:
            return None, "❌ Unsupported format selected."

        return data, filename

    except Exception as e:
        return None, f"❌ Error occurred: {e}"

# Button click
if st.button("📥 Fetch & Download"):
    with st.spinner("Downloading..."):
        data, result = download_website_data(url, format_option)

        if data:
            st.success("✅ Website content downloaded successfully!")

            if format_option == "json":
                st.json(data)
                st.download_button("⬇️ Download JSON", data=str(data), file_name=result, mime="application/json")
            elif format_option == "html":
                st.code(data[:1000], language="html")
                st.download_button("⬇️ Download HTML", data=data, file_name=result, mime="text/html")
            else:  # txt
                st.text_area("📄 Preview (first 1000 chars)", value=data[:1000], height=200)
                st.download_button("⬇️ Download TXT", data=data, file_name=result, mime="text/plain")

        else:
            st.error(result)

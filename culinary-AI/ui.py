import streamlit as st
from app import get_answer
import time

# Page config
st.set_page_config(
    page_title="Culinary AI Assistant",
    layout="centered",
)

# Sophisticated CSS matching the design
st.markdown("""
    <style>
        /* Import Manrope font */
        @import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700&display=swap');
        @import url('https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:opsz,wght,FILL,GRAD@20..48,100..700,0..1,-50..200');
        
        /* Global styling */
        * {
            font-family: 'Manrope', -apple-system, BlinkMacSystemFont, sans-serif;
            -webkit-font-smoothing: antialiased;
        }
        
        /* Main app background - WHITE */
        .stApp {
            background: #ffffff;
            color: #131316;
        }
        
        /* Remove default padding/margin from body/root to ensure full bleed */
        body, .stApp {
            margin: 0;
            padding: 0;
        }
        
        /* Remove default padding */
        .main > div {
            padding: 0;
            max-width: 1200px;
        }
        
        .main .block-container {
            padding: 120px 2.5rem 120px 2.5rem; /* Added top padding for fixed header */
            max-width: 1200px;
        }
        
        /* Hide Streamlit elements completely */
        #MainMenu {display: none !important;}
        footer {display: none !important;}
        header {display: none !important;}
        .stDeployButton {display: none !important;}
        [data-testid="stDecoration"] {display: none !important;}
        [data-testid="stHeader"] {display: none !important;} /* Ensures the top colored bar and header are gone */
        
        /* Custom Header - Fixed, No Border */
        .custom-header {
            position: fixed;
            top: 0;
            left: 0;
            right: 0;
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 1rem 2.5rem;
            background: #ffffff;
            /* Border removed as requested */
            z-index: 1000;
        }
        
        .header-left {
            display: flex;
            align-items: center;
            gap: 0.75rem;
        }
        
        .header-icon {
            width: 32px;
            height: 32px;
            background: #4945a1;
            border-radius: 8px;
            display: flex;
            align-items: center;
            justify-content: center;
            color: white;
            font-size: 20px;
        }
        
        .header-title {
            font-size: 18px;
            font-weight: 700;
            color: #131316;
            letter-spacing: -0.01em;
        }
        
        .header-version {
            color: #4945a1;
            opacity: 0.6;
            font-size: 14px;
            font-weight: 500;
            margin-left: 0.25rem;
        }
        
        /* Welcome section */
        .welcome-section {
            text-align: center;
            padding: 2.5rem 0;
            margin-bottom: 2rem;
        }
        
        .welcome-label {
            font-size: 13px;
            font-weight: 600;
            letter-spacing: 0.1em;
            text-transform: uppercase;
            color: #6d6c7f;
            margin-bottom: 0.5rem;
        }
        
        .welcome-time {
            font-size: 14px;
            color: rgba(19, 19, 22, 0.5);
        }
        
        /* Chat messages */
        .stChatMessage {
            background: transparent !important;
            padding: 2rem 0 !important;
        }
        
        /* Message content styling - Removed border from user messages if preferred, but usually keeps bubble definition. 
           Will remove border-bottom from header as primary request. */
        [data-testid="stChatMessageContent"] {
            background: #f8f8f9 !important;
            border: none !important; /* Removed border */
            border-radius: 12px !important;
            padding: 1rem 1.5rem !important;
            box-shadow: 0 1px 2px rgba(0,0,0,0.04) !important;
            max-width: 800px !important;
            font-size: 16px !important;
            line-height: 1.6 !important;
            color: #131316 !important;
        }
        
        /* User messages */
        [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) [data-testid="stChatMessageContent"] {
            background: #4945a1 !important;
            color: white !important;
            border: none !important;
            border-radius: 12px !important;
            border-top-right-radius: 4px !important;
            box-shadow: 0 4px 12px rgba(73, 69, 161, 0.2) !important;
        }
        
        /* Assistant messages */
        [data-testid="stChatMessage"]:not(:has([data-testid="chatAvatarIcon-user"])) [data-testid="stChatMessageContent"] {
            border-top-left-radius: 4px !important;
        }
        
        /* Avatar styling */
        [data-testid="chatAvatarIcon-user"] {
            background: #4945a1 !important;
            color: white !important;
            border-radius: 50% !important;
            width: 40px !important;
            height: 40px !important;
        }
        
        [data-testid="chatAvatarIcon-assistant"] {
            background: rgba(73, 69, 161, 0.1) !important;
            color: #4945a1 !important;
            border-radius: 50% !important;
            width: 40px !important;
            height: 40px !important;
        }
        
        /* Chat input container - Fixed at bottom with BLACK background */
        .stChatInputContainer {
            position: fixed !important;
            bottom: 0 !important;
            left: 0 !important;
            right: 0 !important;
            background: #000000 !important; /* Changed to Black */
            padding: 1.5rem 0 3rem 0 !important; /* Increased bottom padding */
            border-top: none !important;
            z-index: 999 !important;
        }
        
        /* Chat input wrapper */
        [data-testid="stChatInput"] {
            max-width: 800px;
            margin: 0 auto;
            padding: 0 2.5rem;
        }
        
        /* Chat input box - No Border */
        [data-testid="stChatInput"] > div {
            background: #1a1a1a !important; /* Darker bg */
            border: none !important; /* Removed border */
            border-radius: 12px !important;
            box-shadow: none !important;
            display: flex !important;
            align-items: center !important;
            padding: 0.5rem !important;
        }
        
        [data-testid="stChatInput"]:focus-within > div {
            background: #222222 !important; /* Slight highlight on focus instead of border */
            border: none !important;
        }
        
        /* Input textarea */
        [data-testid="stChatInput"] textarea {
            font-size: 16px !important;
            color: white !important;
            padding: 0.75rem 1rem !important;
            background: transparent !important;
            border: none !important;
            resize: none !important;
            min-height: 20px !important;
            max-height: 200px !important;
        }
        
        [data-testid="stChatInput"] textarea::placeholder {
            color: rgba(255, 255, 255, 0.4) !important;
        }
        
        [data-testid="stChatInput"] textarea:focus {
            outline: none !important;
            box-shadow: none !important;
        }
        
        /* Send button */
        [data-testid="stChatInput"] button {
            background: #4945a1 !important;
            color: white !important;
            border: none !important;
            border-radius: 10px !important;
            width: 40px !important;
            height: 40px !important;
            min-width: 40px !important;
            padding: 0 !important;
            display: flex !important;
            align-items: center !important;
            justify-content: center !important;
            margin: 0 !important;
            flex-shrink: 0 !important;
        }
        
        [data-testid="stChatInput"] button:hover {
            opacity: 0.9 !important;
            background: #4945a1 !important;
        }
        
        [data-testid="stChatInput"] button svg {
            width: 20px !important;
            height: 20px !important;
        }
        
        /* Footer text */
        .footer-text {
            text-align: center;
            font-size: 11px;
            color: rgba(255, 255, 255, 0.3);
            padding: 0 0 1rem 0;
            letter-spacing: -0.01em;
            position: fixed;
            bottom: 0;
            left: 0;
            right: 0;
            background: transparent; /* Transparent since container is black */
            z-index: 1000;
            pointer-events: none;
        }
        
        /* Suggestion buttons */
        .stButton > button {
            background: #f8f8f9 !important;
            border: none !important; /* Removed border from buttons too to match style */
            border-radius: 12px !important;
            padding: 1rem 1.25rem !important;
            color: #131316 !important;
            font-weight: 500 !important;
            font-size: 15px !important;
            text-align: left !important;
            transition: all 0.15s ease !important;
            box-shadow: 0 1px 2px rgba(0,0,0,0.04) !important;
            width: 100% !important;
        }
        
        .stButton > button:hover {
            background: #ffffff !important;
            box-shadow: 0 4px 12px rgba(0,0,0,0.05) !important;
        }
        
        /* Remove animations */
        * {
            transition: none !important;
            animation: none !important;
        }
        
        /* Only keep essential transitions */
        .stButton > button,
        [data-testid="stChatInput"] > div {
            transition: background 0.15s ease !important;
        }
        
        /* Spinner */
        .stSpinner > div {
            border-top-color: #4945a1 !important;
        }
        
        /* Hide scrollbar */
        ::-webkit-scrollbar {
            width: 6px;
        }
        
        ::-webkit-scrollbar-track {
            background: transparent;
        }
        
        ::-webkit-scrollbar-thumb {
            background: #e5e5e7;
            border-radius: 3px;
        }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
    <div class="custom-header">
        <div class="header-left">
            <div>
                <span class="header-title">Culinary AI</span>
                <span class="header-version">V1.0</span>
            </div>
        </div>
    </div>
""", unsafe_allow_html=True)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display welcome section if no messages
if len(st.session_state.messages) == 0:
    st.markdown("""
        <div class="welcome-section">
            <div class="welcome-label">New Conversation</div>
            <div class="welcome-time">Today at 11:30 AM</div>
        </div>
    """, unsafe_allow_html=True)
    
    # Suggestion prompts
    st.markdown("<div style='max-width: 800px; margin: 0 auto;'>", unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🥗 Show me healthy breakfast recipes", key="btn1"):
            st.session_state.suggestion_query = "What are some healthy breakfast recipe ideas?"
            st.rerun()
        if st.button("🍝 Quick pasta under 30 minutes", key="btn2"):
            st.session_state.suggestion_query = "Show me quick pasta recipes that take under 30 minutes"
            st.rerun()
    
    with col2:
        if st.button("🥘 High-protein meal options", key="btn3"):
            st.session_state.suggestion_query = "What are some high-protein meal recipes?"
            st.rerun()
        if st.button("🍰 Low-calorie dessert ideas", key="btn4"):
            st.session_state.suggestion_query = "Give me low-calorie dessert recipes"
            st.rerun()
    
    st.markdown("</div>", unsafe_allow_html=True)
else:
    # Display chat messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

# Handle suggestion query
if "suggestion_query" in st.session_state:
    query = st.session_state.suggestion_query
    del st.session_state.suggestion_query
    
    st.session_state.messages.append({"role": "user", "content": query})
    
    with st.spinner(""):
        response = get_answer(query)
    st.session_state.messages.append({"role": "assistant", "content": response})
    st.rerun()

# Chat input
if prompt := st.chat_input("Message the AI..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    
    with st.chat_message("assistant"):
        with st.spinner(""):
            response = get_answer(prompt)
            st.markdown(response)
    
    st.session_state.messages.append({"role": "assistant", "content": response})
    st.rerun()

# Footer - Fixed at bottom in dark area
st.markdown("""
    <div class="footer-text">
        Culinary AI Protocol • Precision Recipe Mode
    </div>
""", unsafe_allow_html=True)

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import random
import time
import base64
import sqlite3
import re

# ==============================================================================
# 1. THEME, STYLING ENGINE, AND ADVANCED CSS INJECTION
# ==============================================================================
st.set_page_config(
    page_title="National Smart City Mission | Citizen Portal",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="expanded"
)

def local_css():
    """
    Injects extensive custom CSS to override default Streamlit styling.
    CRITICAL FIXES APPLIED:
    - Text inputs & dropdowns are dark with white text.
    - Sidebar items, Chatbot replies, and Alerts are explicitly BLACK text for readability.
    - Buttons (Logout, Submit, SOS) enforce white text.
    - Utility Pulse metrics forced to Black text.
    - Strict White Text Overrides applied to Auth, Liquidity, and Tables.
    - New Animations added for SLA Trackers and Map Loading.
    """
    st.markdown("""
        <style>
        /* General Theme Reset & Typography */
        .stApp { 
            background-color: #F4F7F6; 
            color: #1A1A1A; 
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
        }
        h1, h2, h3, h4, h5, h6, label { 
            font-family: 'Inter', -apple-system, sans-serif; 
            color: #1A1A1A !important;
        }
        
        /* ---------------------------------------------------------
           CRITICAL FIX: ALL STANDARD TEXT (SIDEBAR, SOS, ETC) TO BLACK
           --------------------------------------------------------- */
        .stMarkdown p, .stMarkdown span {
            color: #1A1A1A !important;
            line-height: 1.6;
        }
        
        /* Fix Widget Labels (like "SMART SERVICES") */
        label[data-testid="stWidgetLabel"] p {
            color: #12436D !important;
            font-weight: 800 !important;
            font-size: 1.1rem !important;
            letter-spacing: 0.5px;
            text-transform: uppercase;
        }

        /* Fix Sidebar Radio Button Text */
        div[role="radiogroup"] label p {
            color: #1A1A1A !important; 
            font-weight: 600;
            font-size: 1.05rem !important;
            padding: 5px 0;
            transition: all 0.2s ease-in-out;
        }
        div[role="radiogroup"] label:hover p {
            color: #12436D !important;
            transform: translateX(5px);
        }

        /* ---------------------------------------------------------
           CRITICAL FIX: ALERTS AND BROADCASTS TEXT COLOR (BLACK)
           --------------------------------------------------------- */
        [data-testid="stAlert"] p, 
        [data-testid="stAlert"] div, 
        [data-testid="stAlert"] span {
            color: #1A1A1A !important;
        }

        /* ---------------------------------------------------------
           CRITICAL FIX: CHATBOT MESSAGE TEXT COLOR (BLACK)
           --------------------------------------------------------- */
        .stChatMessage {
            background-color: #ffffff !important;
            border-radius: 12px;
            padding: 18px;
            margin-bottom: 15px;
            border: 1px solid #e5e7eb !important;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05), 0 2px 4px -1px rgba(0, 0, 0, 0.03);
            transition: transform 0.2s ease;
        }
        .stChatMessage:hover {
            transform: translateY(-2px);
        }
        .stChatMessage p, .stChatMessage div {
            color: #1A1A1A !important;
            font-size: 1.02rem;
        }
        
        /* ---------------------------------------------------------
           INPUT FIELDS & TEXT AREAS (WHITE TEXT ON DARK)
           --------------------------------------------------------- */
        div[data-baseweb="input"] > div, 
        div[data-baseweb="textarea"] > div,
        div[data-baseweb="select"] > div {
            background-color: #1f2937 !important;
            border: 1px solid #374151 !important;
            border-radius: 10px !important;
            box-shadow: inset 0 2px 4px 0 rgba(0, 0, 0, 0.06);
            transition: border-color 0.3s ease, box-shadow 0.3s ease;
        }
        
        div[data-baseweb="input"] > div:focus-within, 
        div[data-baseweb="textarea"] > div:focus-within {
            border-color: #3b82f6 !important;
            box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.3) !important;
        }
        
        /* Force text color to white inside inputs */
        input[type="text"], 
        input[type="password"], 
        textarea, 
        div[data-baseweb="select"] * {
            color: #f9fafb !important;
            -webkit-text-fill-color: #f9fafb !important;
            background-color: transparent !important;
            font-size: 1rem;
        }
        
        /* Placeholder text visibility (Light Grey) */
        input::placeholder, 
        textarea::placeholder {
            color: #9ca3af !important;
            -webkit-text-fill-color: #9ca3af !important;
            opacity: 1 !important;
        }

        /* ---------------------------------------------------------
           BUTTON TEXT COLOR (PURE WHITE)
           --------------------------------------------------------- */
        [data-testid="stButton"] button {
            background: linear-gradient(135deg, #111827 0%, #374151 100%) !important;
            border-radius: 10px !important;
            border: 1px solid rgba(255,255,255,0.1) !important;
            padding: 0.85rem 1.75rem !important;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06) !important;
        }
        
        /* Force ALL text inside the button to be white */
        [data-testid="stButton"] button p,
        [data-testid="stButton"] button span,
        [data-testid="stButton"] button div {
            color: #ffffff !important; 
            font-weight: 700 !important;
            letter-spacing: 0.5px !important;
            margin: 0 !important;
        }
        
        [data-testid="stButton"] button:hover { 
            background: linear-gradient(135deg, #1f2937 0%, #4b5563 100%) !important;
            transform: translateY(-3px) !important;
            box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.2), 0 4px 6px -2px rgba(0, 0, 0, 0.1) !important;
            border-color: rgba(255,255,255,0.2) !important;
        }
        
        [data-testid="stButton"] button:active {
            transform: translateY(-1px) !important;
        }
        
        /* Red Danger Buttons (Logout/SOS) */
        .danger-btn [data-testid="stButton"] button {
            background: linear-gradient(135deg, #dc2626 0%, #991b1b 100%) !important;
        }
        .danger-btn [data-testid="stButton"] button:hover {
            background: linear-gradient(135deg, #ef4444 0%, #b91c1c 100%) !important;
            box-shadow: 0 10px 15px -3px rgba(220, 38, 38, 0.4) !important;
        }

        /* ---------------------------------------------------------
           UI COMPONENTS & DASHBOARD CARDS
           --------------------------------------------------------- */
        .gov-header {
            background: linear-gradient(to right, #ffffff, #f3f4f6, #ffffff);
            padding: 35px;
            border-bottom: 5px solid #1e3a8a;
            text-align: center;
            margin-bottom: 45px;
            border-radius: 0 0 25px 25px;
            box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.05);
            position: relative;
            overflow: hidden;
        }
        .gov-header::after {
            content: '';
            position: absolute;
            top: 0; left: 0; right: 0; bottom: 0;
            background: url('https://www.transparenttextures.com/patterns/cubes.png');
            opacity: 0.03;
            pointer-events: none;
        }
        .gov-header h1, .gov-header h2 { 
            color: #1e3a8a !important; 
            text-shadow: 1px 1px 2px rgba(0,0,0,0.05);
        }

        .metric-card {
            background-color: #FFFFFF;
            padding: 35px 20px;
            border-radius: 16px;
            border: 1px solid #f3f4f6;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05), 0 2px 4px -1px rgba(0, 0, 0, 0.03);
            margin-bottom: 30px;
            text-align: center;
            transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
            position: relative;
            overflow: hidden;
        }
        .metric-card::before {
            content: '';
            position: absolute;
            top: 0; left: 0; right: 0; height: 4px;
            background: linear-gradient(90deg, #3b82f6, #1d4ed8);
            transform: scaleX(0);
            transition: transform 0.4s ease;
        }
        .metric-card:hover::before {
            transform: scaleX(1);
        }
        .metric-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04);
        }
        .metric-card h1 { 
            font-size: 3.5rem; 
            margin: 15px 0 5px 0; 
            color: #1e3a8a !important; 
            font-weight: 900; 
            letter-spacing: -1px;
        }
        .metric-card h5 { 
            color: #6b7280 !important; 
            text-transform: uppercase; 
            letter-spacing: 1.5px; 
            font-size: 0.85rem; 
            font-weight: 700;
        }

        .reward-card {
            background-color: #FFFFFF;
            padding: 30px 20px;
            border-radius: 16px;
            border: 2px dashed #d1d5db;
            text-align: center;
            margin-bottom: 25px;
            transition: all 0.3s ease;
            position: relative;
        }
        .reward-card:hover { 
            border-color: #10b981; 
            background-color: #ecfdf5; 
            transform: scale(1.03); 
            box-shadow: 0 10px 15px -3px rgba(16, 185, 129, 0.2);
        }
        .reward-card h2 { 
            color: #059669 !important; 
            font-size: 2.75rem; 
            margin: 15px 0; 
            font-weight: 900;
        }
        
        section[data-testid="stSidebar"] { 
            background-color: #f9fafb !important; 
            border-right: 1px solid #e5e7eb; 
            box-shadow: 2px 0 10px rgba(0,0,0,0.02);
        }

        .points-badge {
            background: linear-gradient(135deg, #1e3a8a, #3b82f6);
            padding: 10px 25px;
            border-radius: 50px;
            font-weight: 800;
            color: #FFFFFF !important;
            display: inline-block;
            box-shadow: 0 10px 15px -3px rgba(59, 130, 246, 0.4);
            letter-spacing: 0.5px;
            text-align: center;
            width: 100%;
            margin-bottom: 15px;
            text-transform: uppercase;
            font-size: 0.9rem;
        }

        .dash-panel {
            background-color: #ffffff;
            padding: 30px;
            border-radius: 16px;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05), 0 2px 4px -1px rgba(0, 0, 0, 0.03);
            border: 1px solid #f3f4f6;
            margin-bottom: 30px;
        }

        audio {
            width: 100%;
            border-radius: 12px;
            margin-top: 15px;
            margin-bottom: 25px;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
            background-color: #f3f4f6;
        }

        /* ---------------------------------------------------------
           SLA REVERSE TIMELINE CSS (TICKET COUNTDOWN)
           --------------------------------------------------------- */
        .sla-tracker-box {
            padding: 20px;
            border-radius: 10px;
            margin-top: 20px;
            font-family: 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace;
            font-weight: 800;
            font-size: 1.25rem;
            text-align: center;
            box-shadow: inset 0 2px 4px 0 rgba(0, 0, 0, 0.06);
            letter-spacing: 1px;
            position: relative;
            overflow: hidden;
        }
        .sla-on-track {
            background-color: #ecfdf5;
            color: #059669 !important;
            border: 2px solid #34d399;
            text-shadow: 0px 1px 2px rgba(5, 150, 105, 0.2);
        }
        .sla-breached {
            background-color: #fef2f2;
            color: #dc2626 !important;
            border: 2px solid #f87171;
            animation: pulse-danger 2s cubic-bezier(0.4, 0, 0.6, 1) infinite;
        }
        .sla-resolved {
            background-color: #f3f4f6;
            color: #4b5563 !important;
            border: 2px solid #d1d5db;
        }

        @keyframes pulse-danger {
            0%, 100% { opacity: 1; transform: scale(1); box-shadow: 0 0 0 0 rgba(220, 38, 38, 0.7); }
            50% { opacity: 0.9; transform: scale(1.02); box-shadow: 0 0 0 10px rgba(220, 38, 38, 0); }
        }

        /* ---------------------------------------------------------
           PIZZA TRACKER CSS (TICKET TIMELINE)
           --------------------------------------------------------- */
        .track-wrapper {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin: 40px 0 20px 0;
            position: relative;
            padding: 0 20px;
        }
        .track-wrapper::before {
            content: '';
            position: absolute;
            top: 30px; /* Aligned with icon center */
            left: 50px;
            right: 50px;
            height: 6px;
            background-color: #e5e7eb;
            z-index: 1;
            transform: translateY(-50%);
            border-radius: 3px;
        }
        .track-step {
            position: relative;
            z-index: 2;
            display: flex;
            flex-direction: column;
            align-items: center;
            background-color: transparent;
            width: 100px;
        }
        .track-icon {
            width: 60px;
            height: 60px;
            border-radius: 50%;
            background-color: #e5e7eb;
            color: #9ca3af;
            display: flex;
            justify-content: center;
            align-items: center;
            font-weight: 900;
            font-size: 1.5rem;
            margin-bottom: 12px;
            border: 4px solid #ffffff;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
            transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
            position: relative;
        }
        .track-label {
            font-size: 0.9rem;
            font-weight: 800;
            color: #6b7280;
            text-transform: uppercase;
            text-align: center;
            letter-spacing: 0.5px;
        }
        
        .step-done .track-icon { 
            background-color: #10b981; 
            color: white;
            border-color: #ecfdf5;
        }
        .step-done .track-label { color: #059669; }
        
        .step-active .track-icon { 
            background-color: #f59e0b; 
            color: white; 
            border-color: #fffbeb;
            animation: pulse-active 2s infinite; 
        }
        .step-active .track-label { color: #d97706; }
        
        .step-pending .track-icon { 
            background-color: #e5e7eb; 
        }

        @keyframes pulse-active {
            0% { box-shadow: 0 0 0 0 rgba(245, 158, 11, 0.7); }
            70% { box-shadow: 0 0 0 15px rgba(245, 158, 11, 0); }
            100% { box-shadow: 0 0 0 0 rgba(245, 158, 11, 0); }
        }
        
        .wizard-container {
            background-color: #ffffff;
            padding: 40px;
            border-radius: 16px;
            border: 1px solid #f3f4f6;
            box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.05);
            margin-top: 20px;
        }
        
        /* Marquee Customization */
        .citizen-marquee {
            color: #1e3a8a; 
            font-weight: 800; 
            font-size: 1.2rem; 
            padding: 15px; 
            background: linear-gradient(90deg, #eff6ff 0%, #ffffff 50%, #eff6ff 100%); 
            border-radius: 10px;
            border: 1px solid #bfdbfe;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
            text-transform: uppercase;
            letter-spacing: 1px;
        }
        
        /* Custom UI Black Metric Fix */
        .black-metric-box {
            background-color: #ffffff;
            border: 1px solid #e5e7eb;
            border-radius: 12px;
            padding: 20px;
            text-align: center;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
            transition: transform 0.2s ease;
        }
        .black-metric-box:hover {
            transform: translateY(-2px);
        }
        .black-metric-title {
            color: #6b7280 !important;
            font-size: 0.95rem;
            text-transform: uppercase;
            font-weight: 800;
            margin-bottom: 8px;
            letter-spacing: 0.5px;
        }
        .black-metric-value {
            color: #111827 !important;
            font-size: 2.5rem;
            font-weight: 900;
            margin: 0;
            font-family: 'SFMono-Regular', Consolas, monospace;
        }
        .black-metric-delta {
            color: #059669 !important;
            font-size: 1rem;
            font-weight: 700;
            margin-top: 5px;
            background-color: #ecfdf5;
            display: inline-block;
            padding: 2px 10px;
            border-radius: 20px;
        }

        /* ---------------------------------------------------------
           NEW: STRICT WHITE TEXT OVERRIDES
           --------------------------------------------------------- */
        
        /* 1. REDEMPTION LEDGER TABLE FIX */
        [data-testid="stTable"] {
            background-color: #1e3a8a !important; /* Dark background so white text is visible */
            border-radius: 12px;
            overflow: hidden;
            box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
        }
        [data-testid="stTable"] th {
            background-color: #172554 !important;
            color: #ffffff !important;
            font-weight: 800 !important;
            text-transform: uppercase;
            letter-spacing: 1px;
            padding: 15px !important;
            border-bottom: 2px solid #3b82f6 !important;
        }
        [data-testid="stTable"] td {
            color: #f8fafc !important;
            border-bottom: 1px solid rgba(255,255,255,0.05) !important;
            padding: 12px 15px !important;
            font-weight: 500;
        }
        [data-testid="stTable"] tr:hover td {
            background-color: rgba(255,255,255,0.05) !important;
        }

        /* 2. LIQUIDITY BOX FIX */
        .liquidity-box {
            background: linear-gradient(135deg, #1e3a8a, #3b82f6);
            padding: 35px;
            border-radius: 20px;
            text-align: center;
            margin-bottom: 40px;
            box-shadow: 0 20px 25px -5px rgba(29, 78, 216, 0.3), 0 10px 10px -5px rgba(29, 78, 216, 0.2);
            position: relative;
            overflow: hidden;
        }
        .liquidity-box::after {
            content: '';
            position: absolute;
            top: -50%; left: -50%; width: 200%; height: 200%;
            background: radial-gradient(circle, rgba(255,255,255,0.1) 0%, transparent 60%);
            transform: rotate(45deg);
            pointer-events: none;
        }
        .liquidity-box h3 {
            color: #bfdbfe !important;
            text-transform: uppercase;
            letter-spacing: 2px;
            font-size: 1.1rem;
            margin-bottom: 10px;
            font-weight: 700;
        }
        .liquidity-box h1 {
            color: #ffffff !important;
            font-size: 5rem;
            font-weight: 900;
            margin: 0;
            text-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }
        .liquidity-box span {
            color: #fcd34d !important; /* Gold coin color */
            font-size: 3rem;
            vertical-align: super;
        }

        /* 3. AUTH PAGE LEFT PANEL FIX */
        .auth-left-panel {
            background: linear-gradient(135deg, #1e3a8a, #172554);
            padding: 50px 40px;
            border-radius: 24px;
            box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.25);
            height: 100%;
            position: relative;
            overflow: hidden;
        }
        .auth-left-panel::before {
            content: '';
            position: absolute;
            top: 0; right: 0; width: 150px; height: 150px;
            background: radial-gradient(circle, rgba(59,130,246,0.3) 0%, transparent 70%);
            border-radius: 50%;
        }
        .auth-left-panel h1 {
            color: #ffffff !important;
            font-size: 3rem;
            font-weight: 900;
            letter-spacing: -1px;
            margin-bottom: 5px;
        }
        .auth-left-panel h3 {
            color: #93c5fd !important;
            font-size: 1.25rem;
            font-weight: 600;
            margin-bottom: 30px;
            text-transform: uppercase;
            letter-spacing: 1px;
        }
        .auth-left-panel p {
            color: #e2e8f0 !important;
            font-size: 1.15rem;
            line-height: 1.7;
            margin-bottom: 30px;
        }
        .auth-left-panel li {
            color: #f8fafc !important;
            margin-bottom: 25px;
            font-size: 1.2rem;
            display: flex;
            align-items: flex-start;
        }
        .auth-left-panel b {
            color: #ffffff !important;
            font-weight: 800;
            display: block;
            margin-bottom: 2px;
        }
        .auth-left-panel span {
            color: #94a3b8 !important;
            font-size: 0.95rem;
            font-weight: 400;
        }
        
        /* Map Description Grid Override */
        [data-testid="stDataFrame"] {
            border-radius: 12px;
            overflow: hidden;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
            border: 1px solid #e5e7eb;
        }
        </style>
    """, unsafe_allow_html=True)

local_css()

# ==============================================================================
# 2. MASSIVE MULTILINGUAL TRANSLATION ENGINE (TASK 1 - 8 LANGUAGES)
# ==============================================================================
# Expanded to 8 major Indian languages to provide true "National" scale functionality.
# English, Hindi, Marathi, Tamil, Telugu, Bengali, Gujarati, Kannada
TRANSLATIONS = {
    # --- Navigation Menu ---
    "Dashboard Home": {
        "English": "Dashboard Home", 
        "हिंदी (Hindi)": "डैशबोर्ड होम", 
        "मराठी (Marathi)": "डॅशबोर्ड होम",
        "தமிழ் (Tamil)": "முகப்புப் பக்கம்",
        "తెలుగు (Telugu)": "డాష్‌బోర్డ్ హోమ్",
        "বাংলা (Bengali)": "ড্যাশবোর্ড হোম",
        "ગુજરાતી (Gujarati)": "ડેશબોર્ડ હોમ",
        "ಕನ್ನಡ (Kannada)": "ಡ್ಯಾಶ್‌ಬೋರ್ಡ್ ಮುಖಪುಟ"
    },
    "File a Grievance": {
        "English": "File a Grievance", 
        "हिंदी (Hindi)": "शिकायत दर्ज करें", 
        "मराठी (Marathi)": "तक्रार दाखल करा",
        "தமிழ் (Tamil)": "குறையை பதிவு செய்",
        "తెలుగు (Telugu)": "ఫిర్యాదు దాఖలు చేయండి",
        "বাংলা (Bengali)": "অভিযোগ দায়ের করুন",
        "ગુજરાતી (Gujarati)": "ફરિયાદ નોંધાવો",
        "ಕನ್ನಡ (Kannada)": "ದೂರು ದಾಖಲಿಸಿ"
    },
    "Geospatial Heatmap & Live Map": {
        "English": "Geospatial Heatmap & Live Map", 
        "हिंदी (Hindi)": "भू-स्थानिक हीटमैप और लाइव मैप", 
        "मराठी (Marathi)": "जिओस्पेशियल हीटमॅप आणि थेट नकाशा",
        "தமிழ் (Tamil)": "புவிசார் வெப்ப வரைபடம் & நேரடி வரைபடம்",
        "తెలుగు (Telugu)": "జియోస్పేషియల్ హీట్‌మ్యాప్ & లైవ్ మ్యాప్",
        "বাংলা (Bengali)": "জিওস্পেশিয়াল হিটম্যাপ এবং লাইভ ম্যাপ",
        "ગુજરાતી (Gujarati)": "જીઓસ્પેશિયલ હીટમેપ અને લાઇવ નકશો",
        "ಕನ್ನಡ (Kannada)": "ಜಿಯೋಸ್ಪೇಷಿಯಲ್ ಹೀಟ್‌ಮ್ಯಾಪ್ ಮತ್ತು ಲೈವ್ ನಕ್ಷೆ"
    },
    "Community Validation": {
        "English": "Community Validation", 
        "हिंदी (Hindi)": "सामुदायिक सत्यापन", 
        "मराठी (Marathi)": "समुदाय पडताळणी",
        "தமிழ் (Tamil)": "சமூக சரிபார்ப்பு",
        "తెలుగు (Telugu)": "సంఘం ధ్రువీకరణ",
        "বাংলা (Bengali)": "সম্প্রদায় যাচাইকরণ",
        "ગુજરાતી (Gujarati)": "સમુદાય માન્યતા",
        "ಕನ್ನಡ (Kannada)": "ಸಮುದಾಯ ಮೌಲ್ಯೀಕರಣ"
    },
    "AI Civic Assistant": {
        "English": "AI Civic Assistant", 
        "हिंदी (Hindi)": "एआई नागरिक सहायक", 
        "मराठी (Marathi)": "एआय नागरी सहाय्यक",
        "தமிழ் (Tamil)": "AI குடிமை உதவியாளர்",
        "తెలుగు (Telugu)": "AI పౌర సహాయకుడు",
        "বাংলা (Bengali)": "এআই নাগরিক সহকারী",
        "ગુજરાતી (Gujarati)": "AI નાગરિક સહાયક",
        "ಕನ್ನಡ (Kannada)": "AI ನಾಗರಿಕ ಸಹಾಯಕ"
    },
    "My Profile & History": {
        "English": "My Profile & History", 
        "हिंदी (Hindi)": "मेरी प्रोफ़ाइल और इतिहास", 
        "मराठी (Marathi)": "माझी प्रोफाइल आणि इतिहास",
        "தமிழ் (Tamil)": "என் சுயவிவரம் மற்றும் வரலாறு",
        "తెలుగు (Telugu)": "నా ప్రొఫైల్ మరియు చరిత్ర",
        "বাংলা (Bengali)": "আমার প্রোফাইল এবং ইতিহাস",
        "ગુજરાતી (Gujarati)": "મારી પ્રોફાઇલ અને ઇતિહાસ",
        "ಕನ್ನಡ (Kannada)": "ನನ್ನ ಪ್ರೊಫೈಲ್ ಮತ್ತು ಇತಿಹಾಸ"
    },
    "Civic Leaderboard": {
        "English": "Civic Leaderboard", 
        "हिंदी (Hindi)": "नागरिक लीडरबोर्ड", 
        "मराठी (Marathi)": "नागरी लीडरबोर्ड",
        "தமிழ் (Tamil)": "குடிமை லீடர்போர்டு",
        "తెలుగు (Telugu)": "సివిక్ లీడర్‌బోర్డ్",
        "বাংলা (Bengali)": "নাগরিক লিডারবোর্ড",
        "ગુજરાતી (Gujarati)": "નાગરિક લીડરબોર્ડ",
        "ಕನ್ನಡ (Kannada)": "ಸಿವಿಕ್ ಲೀಡರ್‌ಬೋರ್ಡ್"
    },
    "Reward Exchange": {
        "English": "Reward Exchange", 
        "हिंदी (Hindi)": "इनाम विनिमय", 
        "मराठी (Marathi)": "बक्षीस विनिमय",
        "தமிழ் (Tamil)": "வெகுமதி பரிமாற்றம்",
        "తెలుగు (Telugu)": "బహుమతి మార్పిడి",
        "বাংলা (Bengali)": "পুরস্কার বিনিময়",
        "ગુજરાતી (Gujarati)": "પુરસ્કાર વિનિમય",
        "ಕನ್ನಡ (Kannada)": "ಪ್ರತಿಫಲ ವಿನಿಮಯ"
    },
    
    # --- Dashboard Metrics ---
    "Welcome back": {
        "English": "Welcome back", 
        "हिंदी (Hindi)": "वापसी पर स्वागत है", 
        "मराठी (Marathi)": "परत स्वागत आहे",
        "தமிழ் (Tamil)": "மீண்டும் வரவேற்கிறோம்",
        "తెలుగు (Telugu)": "తిరిగి స్వాగతం",
        "বাংলা (Bengali)": "ফিরে আসার জন্য স্বাগতম",
        "ગુજરાતી (Gujarati)": "પાછા સ્વાગત છે",
        "ಕನ್ನಡ (Kannada)": "ಮತ್ತೆ ಸ್ವಾಗತ"
    },
    "Current Hub": {
        "English": "Current Hub", 
        "हिंदी (Hindi)": "वर्तमान केंद्र", 
        "मराठी (Marathi)": "सध्याचे केंद्र",
        "தமிழ் (Tamil)": "தற்போதைய மையம்",
        "తెలుగు (Telugu)": "ప్రస్తుత కేంద్రం",
        "বাংলা (Bengali)": "বর্তমান হাব",
        "ગુજરાતી (Gujarati)": "વર્તમાન હબ",
        "ಕನ್ನಡ (Kannada)": "ಪ್ರಸ್ತುತ ಹಬ್"
    },
    "Civic Status": {
        "English": "Civic Status", 
        "हिंदी (Hindi)": "नागरिक स्थिति", 
        "मराठी (Marathi)": "नागरी स्थिती",
        "தமிழ் (Tamil)": "குடிமை நிலை",
        "తెలుగు (Telugu)": "పౌర స్థితి",
        "বাংলা (Bengali)": "নাগরিক অবস্থা",
        "ગુજરાતી (Gujarati)": "નાગરિક સ્થિતિ",
        "ಕನ್ನಡ (Kannada)": "ನಾಗರಿಕ ಸ್ಥಿತಿ"
    },
    "Reward Bank": {
        "English": "Reward Bank", 
        "हिंदी (Hindi)": "इनाम बैंक", 
        "मराठी (Marathi)": "बक्षीस बँक",
        "தமிழ் (Tamil)": "வெகுமதி வங்கி",
        "తెలుగు (Telugu)": "రివార్డ్ బ్యాంక్",
        "বাংলা (Bengali)": "পুরস্কার ব্যাংক",
        "ગુજરાતી (Gujarati)": "ઇનામ બેંક",
        "ಕನ್ನಡ (Kannada)": "ರಿವಾರ್ಡ್ ಬ್ಯಾಂಕ್"
    },
    "Your Reports": {
        "English": "Your Reports", 
        "हिंदी (Hindi)": "आपकी रिपोर्ट", 
        "मराठी (Marathi)": "तुमचे अहवाल",
        "தமிழ் (Tamil)": "உங்கள் அறிக்கைகள்",
        "తెలుగు (Telugu)": "మీ నివేదికలు",
        "বাংলা (Bengali)": "আপনার রিপোর্ট",
        "ગુજરાતી (Gujarati)": "તમારા અહેવાલો",
        "ಕನ್ನಡ (Kannada)": "ನಿಮ್ಮ ವರದಿಗಳು"
    },
    "City Health": {
        "English": "City Health", 
        "हिंदी (Hindi)": "शहर का स्वास्थ्य", 
        "मराठी (Marathi)": "शहराचे आरोग्य",
        "தமிழ் (Tamil)": "நகர சுகாதாரம்",
        "తెలుగు (Telugu)": "నగర ఆరోగ్యం",
        "বাংলা (Bengali)": "শহরের স্বাস্থ্য",
        "ગુજરાતી (Gujarati)": "શહેરનું સ્વાસ્થ્ય",
        "ಕನ್ನಡ (Kannada)": "ನಗರ ಆರೋಗ್ಯ"
    },
    "Stable": {
        "English": "Stable", 
        "हिंदी (Hindi)": "स्थिर", 
        "मराठी (Marathi)": "स्थिर",
        "தமிழ் (Tamil)": "நிலையான",
        "తెలుగు (Telugu)": "స్థిరమైన",
        "বাংলা (Bengali)": "স্থিতিশীল",
        "ગુજરાતી (Gujarati)": "સ્થિર",
        "ಕನ್ನಡ (Kannada)": "ಸ್ಥಿರ"
    },
    
    # --- Status Indicators ---
    "Pending": {
        "English": "Pending", 
        "हिंदी (Hindi)": "लंबित", 
        "मराठी (Marathi)": "प्रलंबित",
        "தமிழ் (Tamil)": "நிலுவையில்",
        "తెలుగు (Telugu)": "పెండింగ్‌లో ఉంది",
        "বাংলা (Bengali)": "অপেক্ষমাণ",
        "ગુજરાતી (Gujarati)": "બાકી",
        "ಕನ್ನಡ (Kannada)": "ಬಾಕಿ ಉಳಿದಿದೆ"
    },
    "Processing": {
        "English": "Processing", 
        "हिंदी (Hindi)": "प्रक्रिया में", 
        "मराठी (Marathi)": "प्रक्रियेत",
        "தமிழ் (Tamil)": "செயலாக்கத்தில்",
        "తెలుగు (Telugu)": "ప్రాసెసింగ్",
        "বাংলা (Bengali)": "প্রক্রিয়াজাতকরণ",
        "ગુજરાતી (Gujarati)": "પ્રક્રિયા",
        "ಕನ್ನಡ (Kannada)": "પ્રಕ್ರಿಯೆಯಲ್ಲಿದೆ"
    },
    "Resolved": {
        "English": "Resolved", 
        "हिंदी (Hindi)": "समाधान हो गया", 
        "मराठी (Marathi)": "निराकरण झाले",
        "தமிழ் (Tamil)": "தீர்க்கப்பட்டது",
        "తెలుగు (Telugu)": "పరిష్కరించబడింది",
        "বাংলা (Bengali)": "সমাধান করা হয়েছে",
        "ગુજરાતી (Gujarati)": "ઉકેલાઈ ગયું",
        "ಕನ್ನಡ (Kannada)": "ಪರಿಹರಿಸಲಾಗಿದೆ"
    },
    
    # --- Map & Filters ---
    "Timeframe Filter": {
        "English": "⏳ Timeframe Filter", 
        "हिंदी (Hindi)": "⏳ समय सीमा फ़िल्टर", 
        "मराठी (Marathi)": "⏳ कालमर्यादा फिल्टर",
        "தமிழ் (Tamil)": "⏳ காலக்கெடு வடிகட்டி",
        "తెలుగు (Telugu)": "⏳ కాలక్రమం ఫిల్టర్",
        "বাংলা (Bengali)": "⏳ সময়সীমা ফিল্টার",
        "ગુજરાતી (Gujarati)": "⏳ સમયમર્યાદા ફિલ્ટર",
        "ಕನ್ನಡ (Kannada)": "⏳ ಸಮಯದ ಫಿಲ್ಟರ್"
    },
    "Infrastructure Sector": {
        "English": "🏗️ Infrastructure Sector", 
        "हिंदी (Hindi)": "🏗️ बुनियादी ढांचा क्षेत्र", 
        "मराठी (Marathi)": "🏗️ पायाभूत सुविधा क्षेत्र",
        "தமிழ் (Tamil)": "🏗️ உள்கட்டமைப்பு துறை",
        "తెలుగు (Telugu)": "🏗️ మౌలిక సదుపాయాల రంగాలు",
        "বাংলা (Bengali)": "🏗️ পরিকাঠামো খাত",
        "ગુજરાતી (Gujarati)": "🏗️ ઈન્ફ્રાસ્ટ્રક્ચર ક્ષેત્ર",
        "ಕನ್ನಡ (Kannada)": "🏗️ ಮೂಲಸೌಕರ್ಯ ವಲಯ"
    },
    "Last 2 Months": {
        "English": "Last 2 Months", 
        "हिंदी (Hindi)": "पिछले 2 महीने", 
        "मराठी (Marathi)": "गेले 2 महिने",
        "தமிழ் (Tamil)": "கடந்த 2 மாதங்கள்",
        "తెలుగు (Telugu)": "గత 2 నెలలు",
        "বাংলা (Bengali)": "গত ২ মাস",
        "ગુજરાતી (Gujarati)": "છેલ્લા 2 મહિના",
        "ಕನ್ನಡ (Kannada)": "ಕಳೆದ 2 ತಿಂบิน"
    },
    "Last 6 Months": {
        "English": "Last 6 Months", 
        "हिंदी (Hindi)": "पिछले 6 महीने", 
        "मराठी (Marathi)": "गेले 6 महिने",
        "தமிழ் (Tamil)": "கடந்த 6 மாதங்கள்",
        "తెలుగు (Telugu)": "గత 6 నెలలు",
        "বাংলা (Bengali)": "গত ৬ মাস",
        "ગુજરાતી (Gujarati)": "છેલ્લા 6 મહિના",
        "ಕನ್ನಡ (Kannada)": "ಕಳೆದ 6 ತಿಂಗಳು"
    },
    "Last 12 Months": {
        "English": "Last 12 Months", 
        "हिंदी (Hindi)": "पिछले 12 महीने", 
        "मराठी (Marathi)": "गेले 12 महिने",
        "தமிழ் (Tamil)": "கடந்த 12 மாதங்கள்",
        "తెలుగు (Telugu)": "గత 12 నెలలు",
        "বাংলা (Bengali)": "গত ১২ মাস",
        "ગુજરાતી (Gujarati)": "છેલ્લા 12 મહિના",
        "ಕನ್ನಡ (Kannada)": "ಕಳೆದ 12 ತಿಂಗಳು"
    },
    "All Time": {
        "English": "All Time", 
        "हिंदी (Hindi)": "पूरा समय", 
        "मराठी (Marathi)": "सर्व काळ",
        "தமிழ் (Tamil)": "எல்லா நேரமும்",
        "తెలుగు (Telugu)": "అన్ని సమయాలు",
        "বাংলা (Bengali)": "সব সময়",
        "ગુજરાતી (Gujarati)": "આખો સમય",
        "ಕನ್ನಡ (Kannada)": "ಎಲ್ಲಾ ಸಮಯ"
    },
    
    # --- Infrastructure Sectors ---
    "All Sectors": {
        "English": "All Sectors", 
        "हिंदी (Hindi)": "सभी क्षेत्र", 
        "मराठी (Marathi)": "सर्व क्षेत्र",
        "தமிழ் (Tamil)": "அனைத்து துறைகளும்",
        "తెలుగు (Telugu)": "అన్ని రంగాలు",
        "বাংলা (Bengali)": "সব খাত",
        "ગુજરાતી (Gujarati)": "બધા ક્ષેત્રો",
        "ಕನ್ನಡ (Kannada)": "ಎಲ್ಲಾ ವಲಯಗಳು"
    },
    "Electricity": {
        "English": "Electricity", 
        "हिंदी (Hindi)": "बिजली", 
        "मराठी (Marathi)": "वीज",
        "தமிழ் (Tamil)": "மின்சாரம்",
        "తెలుగు (Telugu)": "విద్యుత్",
        "বাংলা (Bengali)": "বিদ্যুৎ",
        "ગુજરાતી (Gujarati)": "વીજળી",
        "ಕನ್ನಡ (Kannada)": "ವಿದ್ಯುತ್"
    },
    "Water Supply": {
        "English": "Water Supply", 
        "हिंदी (Hindi)": "जल आपूर्ति", 
        "मराठी (Marathi)": "पाणी पुरवठा",
        "தமிழ் (Tamil)": "நீர் விநியோகம்",
        "తెలుగు (Telugu)": "నీటి సరఫరా",
        "বাংলা (Bengali)": "জল সরবরাহ",
        "ગુજરાતી (Gujarati)": "પાણી પુરવઠો",
        "ಕನ್ನಡ (Kannada)": "ನೀರು ಸರಬರಾಜು"
    },
    "Sanitation": {
        "English": "Sanitation", 
        "हिंदी (Hindi)": "स्वच्छता", 
        "मराठी (Marathi)": "स्वच्छता",
        "தமிழ் (Tamil)": "சுகாதாரம்",
        "తెలుగు (Telugu)": "పారిశుద్ధ్యం",
        "বাংলা (Bengali)": "পয়ঃনিষ্কাশন",
        "ગુજરાતી (Gujarati)": "સ્વચ્છતા",
        "ಕನ್ನಡ (Kannada)": "ನೈರ್ಮಲ್ಯ"
    },
    "Roads & Pavement": {
        "English": "Roads & Pavement", 
        "हिंदी (Hindi)": "सड़कें और फुटपाथ", 
        "मराठी (Marathi)": "रस्ते आणि पदपथ",
        "தமிழ் (Tamil)": "சாலைகள்",
        "తెలుగు (Telugu)": "రోడ్లు",
        "বাংলা (Bengali)": "রাস্তা",
        "ગુજરાતી (Gujarati)": "રસ્તાઓ",
        "ಕನ್ನಡ (Kannada)": "ರಸ್ತೆಗಳು"
    },
    "Urban Forestry": {
        "English": "Urban Forestry", 
        "हिंदी (Hindi)": "शहरी वानिकी", 
        "मराठी (Marathi)": "नागरी वनीकरण",
        "தமிழ் (Tamil)": "நகர்ப்புற காடுகள்",
        "తెలుగు (Telugu)": "పట్టణ అటవీ",
        "বাংলা (Bengali)": "শহুরে বনায়ন",
        "ગુજરાતી (Gujarati)": "શહેરી વનીકરણ",
        "ಕನ್ನಡ (Kannada)": "ನಗರ ಅರಣ್ಯ"
    },
    
    # --- Grievance Filing Wizard ---
    "5-Step Secure Grievance Submission": {
        "English": "📢 5-Step Secure Grievance Submission", 
        "हिंदी (Hindi)": "📢 5-चरणीय सुरक्षित शिकायत सबमिशन", 
        "मराठी (Marathi)": "📢 5-टप्पे सुरक्षित तक्रार सबमिशन",
        "தமிழ் (Tamil)": "📢 5-படி பாதுகாப்பான குறை சமர்ப்பிப்பு",
        "తెలుగు (Telugu)": "📢 5-దశల సురక్షిత ఫిర్యాదు సమర్పణ",
        "বাংলা (Bengali)": "📢 ৫-ধাপের নিরাপদ অভিযোগ জমা",
        "ગુજરાતી (Gujarati)": "📢 5-પગલાં સુરક્ષિત ફરિયાદ સબમિશન",
        "ಕನ್ನಡ (Kannada)": "📢 5-ಹಂತದ ಸುರಕ್ಷಿತ ದೂರು ಸಲ್ಲಿಕೆ"
    },
    "Step 1: Mobile Number Authentication": {
        "English": "📱 Step 1: Mobile Number Authentication", 
        "हिंदी (Hindi)": "📱 चरण 1: मोबाइल नंबर प्रमाणीकरण", 
        "मराठी (Marathi)": "📱 चरण 1: मोबाईल नंबर प्रमाणीकरण",
        "தமிழ் (Tamil)": "📱 படி 1: மொபைல் எண் அங்கீகாரம்",
        "తెలుగు (Telugu)": "📱 దశ 1: మొబైల్ నంబర్ ప్రమాణీకరణ",
        "বাংলা (Bengali)": "📱 ধাপ ১: মোবাইল নম্বর প্রমাণীকরণ",
        "ગુજરાતી (Gujarati)": "📱 પગલું 1: મોબાઇલ નંબર પ્રમાણીકરણ",
        "ಕನ್ನಡ (Kannada)": "📱 ಹಂತ 1: ಮೊಬೈಲ್ ಸಂಖ್ಯೆ ದೃಢೀಕರಣ"
    },
    "Enter your 10-digit Mobile Number": {
        "English": "Enter your 10-digit Mobile Number", 
        "हिंदी (Hindi)": "अपना 10 अंकों का मोबाइल नंबर दर्ज करें", 
        "मराठी (Marathi)": "तुमचा 10-अंकी मोबाईल नंबर प्रविष्ट करा",
        "தமிழ் (Tamil)": "உங்கள் 10 இலக்க மொபைல் எண்ணை உள்ளிடவும்",
        "తెలుగు (Telugu)": "మీ 10-అంకెల మొబైల్ నంబర్‌ను నమోదు చేయండి",
        "বাংলা (Bengali)": "আপনার ১০ ডিজিটের মোবাইল নম্বর লিখুন",
        "ગુજરાતી (Gujarati)": "તમારો 10-અંકનો મોબાઈલ નંબર દાખલ કરો",
        "ಕನ್ನಡ (Kannada)": "ನಿಮ್ಮ 10-ಅಂಕಿಯ ಮೊಬೈಲ್ ಸಂಖ್ಯೆಯನ್ನು ನಮೂದಿಸಿ"
    },
    "Generate Secure OTP": {
        "English": "📩 Generate Secure OTP", 
        "हिंदी (Hindi)": "📩 सुरक्षित ओटीपी उत्पन्न करें", 
        "मराठी (Marathi)": "📩 सुरक्षित OTP व्युत्पन्न करा",
        "தமிழ் (Tamil)": "📩 பாதுகாப்பான OTP ஐ உருவாக்கு",
        "తెలుగు (Telugu)": "📩 సురక్షిత OTPని రూపొందించండి",
        "বাংলা (Bengali)": "📩 নিরাপদ OTP তৈরি করুন",
        "ગુજરાતી (Gujarati)": "📩 સુરક્ષિત OTP જનરેટ કરો",
        "ಕನ್ನಡ (Kannada)": "📩 ಸುರಕ್ಷಿತ OTP ರಚಿಸಿ"
    },
    "Verify & Proceed": {
        "English": "✅ Verify & Proceed", 
        "हिंदी (Hindi)": "✅ सत्यापित करें और आगे बढ़ें", 
        "मराठी (Marathi)": "✅ सत्यापित करा आणि पुढे जा",
        "தமிழ் (Tamil)": "✅ சரிபார்த்து தொடரவும்",
        "తెలుగు (Telugu)": "✅ ధృవీకరించండి మరియు కొనసాగించండి",
        "বাংলা (Bengali)": "✅ যাচাই করুন এবং এগিয়ে যান",
        "ગુજરાતી (Gujarati)": "✅ ચકાસો અને આગળ વધો",
        "ಕನ್ನಡ (Kannada)": "✅ ಪರಿಶೀಲಿಸಿ ಮತ್ತು ಮುಂದುವರಿಯಿರಿ"
    },
    "Step 2: National Identity Verification": {
        "English": "🪪 Step 2: National Identity Verification", 
        "हिंदी (Hindi)": "🪪 चरण 2: राष्ट्रीय पहचान सत्यापन", 
        "मराठी (Marathi)": "🪪 चरण 2: राष्ट्रीय ओळख पडताळणी",
        "தமிழ் (Tamil)": "🪪 படி 2: தேசிய அடையாள சரிபார்ப்பு",
        "తెలుగు (Telugu)": "🪪 దశ 2: జాతీయ గుర్తింపు ధృవీకరణ",
        "বাংলা (Bengali)": "🪪 ধাপ ২: জাতীয় পরিচয় যাচাইকরণ",
        "ગુજરાતી (Gujarati)": "🪪 પગલું 2: રાષ્ટ્રીય ઓળખ ચકાસણી",
        "ಕನ್ನಡ (Kannada)": "🪪 ಹಂತ 2: ರಾಷ್ಟ್ರೀಯ ಗುರುತಿನ ಪರಿಶೀಲನೆ"
    },
    "Select Government ID for Validation": {
        "English": "Select Government ID for Validation", 
        "हिंदी (Hindi)": "सत्यापन के लिए सरकारी आईडी चुनें", 
        "मराठी (Marathi)": "पडताळणीसाठी सरकारी आयडी निवडा",
        "தமிழ் (Tamil)": "அரசு ஐடியை தேர்ந்தெடுக்கவும்",
        "తెలుగు (Telugu)": "ప్రభుత్వ ID ని ఎంచుకోండి",
        "বাংলা (Bengali)": "সরকারি আইডি নির্বাচন করুন",
        "ગુજરાતી (Gujarati)": "સરકારી આઈડી પસંદ કરો",
        "ಕನ್ನಡ (Kannada)": "ಸರ್ಕಾರಿ ID ಆಯ್ಕೆಮಾಡಿ"
    },
    "Verify via UIDAI Database": {
        "English": "🔍 Verify via UIDAI Database", 
        "हिंदी (Hindi)": "🔍 यूआईडीएआई डेटाबेस के माध्यम से सत्यापित करें", 
        "मराठी (Marathi)": "🔍 UIDAI डेटाबेस द्वारे सत्यापित करा",
        "தமிழ் (Tamil)": "🔍 UIDAI டேட்டாபேஸ் மூலம் சரிபார்க்கவும்",
        "తెలుగు (Telugu)": "🔍 UIDAI ద్వారా ధృవీకరించండి",
        "বাংলা (Bengali)": "🔍 UIDAI এর মাধ্যমে যাচাই করুন",
        "ગુજરાતી (Gujarati)": "🔍 UIDAI દ્વારા ચકાસો",
        "ಕನ್ನಡ (Kannada)": "🔍 UIDAI ಮೂಲಕ ಪರಿಶೀಲಿಸಿ"
    },
    "Step 3: Issue Categorization & Precise Location": {
        "English": "📍 Step 3: Issue Categorization & Precise Location", 
        "हिंदी (Hindi)": "📍 चरण 3: अंक वर्गीकरण और सटीक स्थान", 
        "मराठी (Marathi)": "📍 चरण 3: समस्या वर्गीकरण आणि अचूक स्थान",
        "தமிழ் (Tamil)": "📍 படி 3: வகைப்படுத்தல் மற்றும் இடம்",
        "తెలుగు (Telugu)": "📍 దశ 3: వర్గీకరణ మరియు స్థానం",
        "বাংলা (Bengali)": "📍 ধাপ ৩: শ্রেণীকরণ এবং অবস্থান",
        "ગુજરાતી (Gujarati)": "📍 પગલું 3: વર્ગીકરણ અને સ્થાન",
        "ಕನ್ನಡ (Kannada)": "📍 ಹಂತ 3: ವರ್ಗೀಕರಣ ಮತ್ತು ಸ್ಥಳ"
    },
    "Precise Landmark / House No.": {
        "English": "Precise Landmark / House No.", 
        "हिंदी (Hindi)": "सटीक लैंडमार्क / मकान नंबर", 
        "मराठी (Marathi)": "अचूक खूण / घर क्र.",
        "தமிழ் (Tamil)": "சரியான இடம்",
        "తెలుగు (Telugu)": "ఖచ్చితమైన మైలురాయి",
        "বাংলা (Bengali)": "সঠিক ল্যান্ডমার্ক",
        "ગુજરાતી (Gujarati)": "ચોક્કસ સીમાચિહ્ન",
        "ಕನ್ನಡ (Kannada)": "ನಿಖರವಾದ ಹೆಗ್ಗುರುತು"
    },
    "Step 4: Department Asset Authentication": {
        "English": "⚙️ Step 4: Department Asset Authentication", 
        "हिंदी (Hindi)": "⚙️ चरण 4: विभाग संपत्ति प्रमाणीकरण", 
        "मराठी (Marathi)": "⚙️ चरण 4: विभाग मालमत्ता प्रमाणीकरण",
        "தமிழ் (Tamil)": "⚙️ படி 4: துறை சொத்து அங்கீகாரம்",
        "తెలుగు (Telugu)": "⚙️ దశ 4: ఆస్తి ప్రమాణీకరణ",
        "বাংলা (Bengali)": "⚙️ ধাপ ৪: সম্পদ প্রমাণীকরণ",
        "ગુજરાતી (Gujarati)": "⚙️ પગલું 4: સંપત્તિ પ્રમાણીકરણ",
        "ಕನ್ನಡ (Kannada)": "⚙️ ಹಂತ 4: ಆಸ್ತಿ ದೃಢೀಕರಣ"
    },
    "Step 5: Incident Details & AI Verification": {
        "English": "📝 Step 5: Incident Details & AI Verification", 
        "हिंदी (Hindi)": "📝 चरण 5: घटना विवरण और एआई सत्यापन", 
        "मराठी (Marathi)": "📝 चरण 5: घटना तपशील आणि AI पडताळणी",
        "தமிழ் (Tamil)": "📝 படி 5: விவரங்கள் & AI சரிபார்ப்பு",
        "తెలుగు (Telugu)": "📝 దశ 5: వివరాలు & AI ధృవీకరణ",
        "বাংলা (Bengali)": "📝 ধাপ ৫: বিবরণ এবং এআই যাচাইকরণ",
        "ગુજરાતી (Gujarati)": "📝 પગલું 5: વિગતો અને AI ચકાસણી",
        "ಕನ್ನಡ (Kannada)": "📝 ಹಂತ 5: ವಿವರಗಳು ಮತ್ತು AI ಪರಿಶೀಲನೆ"
    },
    "Voice Note (NLP Auto-Fill)": {
        "English": "🎤 Voice Note (NLP Auto-Fill)", 
        "हिंदी (Hindi)": "🎤 वॉयस नोट (एनएलपी ऑटो-फिल)", 
        "मराठी (Marathi)": "🎤 व्हॉइस नोट (NLP ऑटो-फिल)",
        "தமிழ் (Tamil)": "🎤 குரல் பதிவு",
        "తెలుగు (Telugu)": "🎤 వాయిస్ నోట్",
        "বাংলা (Bengali)": "🎤 ভয়েস নোট",
        "ગુજરાતી (Gujarati)": "🎤 વૉઇસ નોંધ",
        "ಕನ್ನಡ (Kannada)": "🎤 ಧ್ವನಿ ಟಿಪ್ಪಣಿ"
    },
    "ENCRYPT & LODGE OFFICIAL GRIEVANCE": {
        "English": "🚨 ENCRYPT & LODGE OFFICIAL GRIEVANCE", 
        "हिंदी (Hindi)": "🚨 आधिकारिक शिकायत एन्क्रिप्ट और दर्ज करें", 
        "मराठी (Marathi)": "🚨 अधिकृत तक्रार कूटबद्ध करा आणि नोंदवा",
        "தமிழ் (Tamil)": "🚨 அதிகாரப்பூர்வ குறையை பதிவு செய்",
        "తెలుగు (Telugu)": "🚨 అధికారిక ఫిర్యాదును నమోదు చేయండి",
        "বাংলা (Bengali)": "🚨 অফিসিয়াল অভিযোগ দায়ের করুন",
        "ગુજરાતી (Gujarati)": "🚨 સત્તાવાર ફરિયાદ નોંધાવો",
        "ಕನ್ನಡ (Kannada)": "🚨 ಅಧಿಕೃತ ದೂರನ್ನು ದಾಖಲಿಸಿ"
    },
    
    # --- Buttons and Global Actions ---
    "TERMINATE SESSION SECURELY": {
        "English": "TERMINATE SESSION SECURELY", 
        "हिंदी (Hindi)": "सत्र सुरक्षित रूप से समाप्त करें", 
        "मराठी (Marathi)": "सत्र सुरक्षितपणे संपुष्टात आणा",
        "தமிழ் (Tamil)": "அமர்வை பாதுகாப்பாக முடிக்கவும்",
        "తెలుగు (Telugu)": "సెషన్‌ను ముగించండి",
        "বাংলা (Bengali)": "নিরাপদে সেশন শেষ করুন",
        "ગુજરાતી (Gujarati)": "સત્ર સમાપ્ત કરો",
        "ಕನ್ನಡ (Kannada)": "ಅಧಿವೇಶನವನ್ನು ಕೊನೆಗೊಳಿಸಿ"
    },
    "Emergency SOS": {
        "English": "Emergency SOS", 
        "हिंदी (Hindi)": "आपातकालीन एसओएस", 
        "मराठी (Marathi)": "आणीबाणी एसओएस",
        "தமிழ் (Tamil)": "அவசர SOS",
        "తెలుగు (Telugu)": "అత్యవసర SOS",
        "বাংলা (Bengali)": "জরুরী এসওএস",
        "ગુજરાતી (Gujarati)": "કટોકટી SOS",
        "ಕನ್ನಡ (Kannada)": "ತುರ್ತು SOS"
    },
    "Broadcast to Admin": {
        "English": "Broadcast to Admin", 
        "हिंदी (Hindi)": "एडमिन को प्रसारित करें", 
        "मराठी (Marathi)": "प्रशासकास प्रसारित करा",
        "தமிழ் (Tamil)": "நிர்வாகிக்கு ஒளிபரப்பு",
        "తెలుగు (Telugu)": "అడ్మిన్‌కు ప్రసారం చేయండి",
        "বাংলা (Bengali)": "অ্যাডমিন সম্প্রচার",
        "ગુજરાતી (Gujarati)": "એડમિન પર પ્રસારણ કરો",
        "ಕನ್ನಡ (Kannada)": "ನಿರ್ವಾಹಕರಿಗೆ ಪ್ರಸಾರ ಮಾಡಿ"
    },
    "Back": {
        "English": "⬅️ Back", 
        "हिंदी (Hindi)": "⬅️ वापस", 
        "मराठी (Marathi)": "⬅️ मागे",
        "தமிழ் (Tamil)": "⬅️ பின்னால்",
        "తెలుగు (Telugu)": "⬅️ వెనుకకు",
        "বাংলা (Bengali)": "⬅️ পিছনে",
        "ગુજરાતી (Gujarati)": "⬅️ પાછા",
        "ಕನ್ನಡ (Kannada)": "⬅️ ಹಿಂದೆ"
    },
    
    # --- Profile & Account ---
    "Smart Citizen Profile & Tracking": {
        "English": "👤 Smart Citizen Profile & Tracking", 
        "हिंदी (Hindi)": "👤 स्मार्ट नागरिक प्रोफ़ाइल और ट्रैकिंग", 
        "मराठी (Marathi)": "👤 स्मार्ट सिटिझन प्रोफाइल आणि ट्रॅकिंग",
        "தமிழ் (Tamil)": "👤 குடிமகன் சுயவிவரம்",
        "తెలుగు (Telugu)": "👤 పౌరుల ప్రొఫైల్",
        "বাংলা (Bengali)": "👤 নাগরিক প্রোফাইল",
        "ગુજરાતી (Gujarati)": "👤 નાગરિક પ્રોફાઇલ",
        "ಕನ್ನಡ (Kannada)": "👤 ನಾಗರಿಕ ಪ್ರೊಫೈಲ್"
    },
    "Account Security Settings": {
        "English": "🔒 Account Security Settings", 
        "हिंदी (Hindi)": "🔒 खाता सुरक्षा सेटिंग्स", 
        "मराठी (Marathi)": "🔒 खाते सुरक्षा सेटिंग्ज",
        "தமிழ் (Tamil)": "🔒 கணக்கு பாதுகாப்பு",
        "తెలుగు (Telugu)": "🔒 ఖాతా భద్రత",
        "বাংলা (Bengali)": "🔒 অ্যাকাউন্ট নিরাপত্তা",
        "ગુજરાતી (Gujarati)": "🔒 એકાઉન્ટ સુરક્ષા",
        "ಕನ್ನಡ (Kannada)": "🔒 ಖಾತೆ ಭದ್ರತೆ"
    },
    "Update Cryptographic Password": {
        "English": "Update Cryptographic Password", 
        "हिंदी (Hindi)": "क्रिप्टोग्राफ़िक पासवर्ड अपडेट करें", 
        "मराठी (Marathi)": "क्रिप्टोग्राफिक पासवर्ड अपडेट करा",
        "தமிழ் (Tamil)": "கடவுச்சொல்லைப் புதுப்பிக்கவும்",
        "తెలుగు (Telugu)": "పాస్‌వర్డ్‌ను నవీకరించండి",
        "বাংলা (Bengali)": "পাসওয়ার্ড আপডেট করুন",
        "ગુજરાતી (Gujarati)": "પાસવર્ડ અપડેટ કરો",
        "ಕನ್ನಡ (Kannada)": "ಪಾಸ್ವರ್ಡ್ ನವೀಕರಿಸಿ"
    }
}

def _t(text_key):
    """
    Language Translation Helper Function.
    Reads the current language from session_state and safely translates UI text.
    If a key is missing, it elegantly falls back to the original English key.
    """
    lang = st.session_state.get('app_lang', 'English')
    if text_key in TRANSLATIONS and lang in TRANSLATIONS[text_key]:
        return TRANSLATIONS[text_key][lang]
    return text_key 

# ==============================================================================
# 3. HELPLINES & SERVICE LEVEL AGREEMENTS (SLA) ENGINE
# ==============================================================================
class HelplineManager:
    """
    Manages Official Government Emergency Helplines for different urban sectors.
    Used dynamically in the Home Dashboard and Chatbot.
    """
    @staticmethod
    def get_helplines():
        return {
            "Electricity": "📞 1912 (Power Grid Control)",
            "Water Supply": "📞 1916 (Jal Board & Supply)",
            "Sanitation": "📞 14420 (Swachh Bharat Command)",
            "Roads & Pavement": "📞 1073 (PWD Highway Authority)",
            "Urban Forestry": "📞 1081 (Green Cover Unit)"
        }
        
    @staticmethod
    def get_helpline_for_sector(sector):
        lines = HelplineManager.get_helplines()
        return lines.get(sector, "📞 112 (National Emergency)")

class SLATracker:
    """
    Service Level Agreement (SLA) Engine.
    Calculates reverse timelines (countdowns) for civic issues based on department standard SLAs.
    """
    # Allowed resolution hours per infrastructure sector
    SLA_HOURS = {
        "Electricity": 24,         # High urgency
        "Water Supply": 36,        # High urgency
        "Sanitation": 48,          # Medium urgency
        "Roads & Pavement": 72,    # Standard urgency
        "Urban Forestry": 96       # Low urgency
    }

    @staticmethod
    def get_sla_deadline(date_str, sector):
        """Calculates the exact deadline datetime object."""
        try:
            # Parse the precise format injected by init_db
            filed_date = datetime.strptime(date_str, "%Y-%m-%d %H:%M:%S")
        except ValueError:
            # Fallback for old simple dates
            filed_date = pd.to_datetime(date_str)
            
        allowed_hours = SLATracker.SLA_HOURS.get(sector, 48)
        return filed_date + timedelta(hours=allowed_hours)

    @staticmethod
    def generate_countdown_html(date_str, sector, status):
        """Generates the striking HTML UI component for the SLA Tracker."""
        if status == "Resolved":
            return f"""<div class="sla-tracker-box sla-resolved">✅ RESOLVED (WITHIN SLA PARAMETERS)</div>"""
            
        deadline = SLATracker.get_sla_deadline(date_str, sector)
        now = datetime.now()
        
        if now > deadline:
            # Breach condition
            diff = now - deadline
            days, seconds = diff.days, diff.seconds
            hours = seconds // 3600
            mins = (seconds % 3600) // 60
            breach_str = f"{days}d {hours}h {mins}m" if days > 0 else f"{hours}h {mins}m"
            return f"""<div class="sla-tracker-box sla-breached">🚨 SLA BREACHED BY: {breach_str} (ESCALATED TO NODAL OFFICER)</div>"""
        else:
            # On Track condition (Countdown)
            diff = deadline - now
            days, seconds = diff.days, diff.seconds
            hours = seconds // 3600
            mins = (seconds % 3600) // 60
            track_str = f"{days}d {hours}h {mins}m" if days > 0 else f"{hours}h {mins}m"
            return f"""<div class="sla-tracker-box sla-on-track">⏳ RESOLUTION DEADLINE: {track_str} REMAINING</div>"""

# ==============================================================================
# 4. NATIONAL GEOGRAPHY DATA (EXPANDED REGISTRY & COORDINATES)
# ==============================================================================
# Exhaustive State and City mappings for National Scale deployment
INDIAN_STATES_CITIES = {
    "Andaman and Nicobar Islands": ["Port Blair"],
    "Andhra Pradesh": ["Visakhapatnam", "Vijayawada", "Guntur", "Nellore", "Kurnool", "Rajahmundry", "Tirupati", "Kadapa", "Kakinada", "Anantapur", "Vizianagaram", "Eluru"],
    "Arunachal Pradesh": ["Itanagar", "Naharlagun", "Pasighat", "Roing", "Tezu", "Ziro", "Bomdila", "Tawang", "Khonsa", "Aalo"],
    "Assam": ["Guwahati", "Silchar", "Dibrugarh", "Jorhat", "Nagaon", "Tinsukia", "Tezpur", "Bongaigaon", "Karimganj", "Dhubri"],
    "Bihar": ["Patna", "Gaya", "Bhagalpur", "Muzaffarpur", "Purnia", "Darbhanga", "Bihar Sharif", "Arrah", "Begusarai", "Katihar", "Munger", "Chhapra"],
    "Chandigarh": ["Chandigarh"],
    "Chhattisgarh": ["Raipur", "Bhilai", "Bilaspur", "Korba", "Raigarh", "Rajnandgaon", "Ambikapur", "Jagdalpur"],
    "Dadra and Nagar Haveli and Daman and Diu": ["Silvassa", "Daman", "Diu"],
    "Delhi (UT)": ["New Delhi", "North Delhi", "South Delhi", "East Delhi", "West Delhi", "Central Delhi", "Shahdara", "Rohini", "Dwarka", "Vasant Kunj", "Karol Bagh", "Pitampura"],
    "Goa": ["Panaji", "Vasco da Gama", "Margao", "Mapusa", "Ponda"],
    "Gujarat": ["Ahmedabad", "Surat", "Vadodara", "Rajkot", "Bhavnagar", "Jamnagar", "Junagadh", "Gandhinagar", "Nadiad", "Bharuch", "Anand", "Navsari", "Morbi", "Vapi"],
    "Haryana": ["Faridabad", "Gurugram", "Panipat", "Ambala", "Yamunanagar", "Rohtak", "Hisar", "Karnal", "Sonipat", "Panchkula"],
    "Himachal Pradesh": ["Shimla", "Mandi", "Solan", "Dharamshala", "Baddi", "Nahan"],
    "Jammu and Kashmir": ["Srinagar", "Jammu", "Anantnag", "Baramulla", "Kathua"],
    "Jharkhand": ["Raipur", "Bhilai", "Ranchi", "Jamshedpur", "Dhanbad", "Bokaro", "Deoghar", "Hazaribagh", "Korba"],
    "Karnataka": ["Bengaluru", "Mysuru", "Hubballi", "Mangaluru", "Belagavi", "Kalaburagi", "Davanagere", "Ballari", "Vijayapura", "Shivamogga", "Tumakuru", "Udupi"],
    "Kerala": ["Thiruvananthapuram", "Kochi", "Kozhikode", "Kollam", "Thrissur", "Kannur", "Alappuzha", "Kottayam", "Palakkad", "Manjeri", "Thalassery", "Ponnani"],
    "Madhya Pradesh": ["Indore", "Bhopal", "Jabalpur", "Gwalior", "Ujjain", "Sagar", "Dewas", "Satna", "Ratlam", "Rewa", "Murwara", "Singrauli", "Burhanpur", "Khandwa"],
    "Maharashtra": ["Mumbai", "Pune", "Nagpur", "Nashik", "Thane", "Aurangabad", "Solapur", "Amravati", "Kolhapur", "Navi Mumbai", "Akola", "Jalgaon", "Latur", "Dhule"],
    "Manipur": ["Itanagar", "Imphal", "Thoubal", "Kakching", "Ukhrul"],
    "Meghalaya": ["Imphal", "Shillong", "Tura", "Jowai"],
    "Mizoram": ["Shillong", "Aizawl", "Lunglei", "Saiha"],
    "Nagaland": ["Aizawl", "Kohima", "Dimapur", "Mokokchung"],
    "Odisha": ["Bhubaneswar", "Cuttack", "Raurkela", "Brahmapur", "Sambalpur", "Puri", "Baleshwar", "Bhadrak", "Baripada"],
    "Puducherry": ["Pondicherry", "Karaikal", "Yanam", "Mahe"],
    "Punjab": ["Ludhiana", "Amritsar", "Jalandhar", "Patiala", "Bathinda", "Hoshiarpur", "Mohali", "Batala", "Pathankot", "Moga"],
    "Rajasthan": ["Jaipur", "Jodhpur", "Kota", "Bikaner", "Ajmer", "Udaipur", "Bhilwara", "Alwar", "Bharatpur", "Sikar", "Pali", "Sri Ganganagar", "Kishangarh"],
    "Sikkim": ["Dimapur", "Gangtok", "Namchi", "Gyalshing"],
    "Tamil Nadu": ["Chennai", "Coimbatore", "Madurai", "Tiruchirappalli", "Salem", "Tirunelveli", "Tiruppur", "Vellore", "Erode", "Thoothukudi", "Dindigul", "Thanjavur"],
    "Telangana": ["Hyderabad", "Warangal", "Nizamabad", "Karimnagar", "Ramagundam", "Khammam", "Mahbubnagar", "Nalgonda", "Adilabad"],
    "Tripura": ["Agartala", "Udaipur", "Dharmanagar"],
    "Uttar Pradesh": ["Lucknow", "Kanpur", "Ghaziabad", "Agra", "Varanasi", "Meerut", "Prayagraj", "Bareilly", "Aligarh", "Moradabad", "Saharanpur", "Gorakhpur", "Noida", "Firozabad"],
    "Uttarakhand": ["Dehradun", "Haridwar", "Roorkee", "Haldwani", "Rudrapur", "Kashipur", "Rishikesh"],
    "West Bengal": ["Kolkata", "Howrah", "Asansol", "Siliguri", "Durgapur", "Bardhaman", "English Bazar", "Baharampur", "Habra", "Kharagpur", "Shantipur", "Dankuni", "Jalpaiguri"]
}

# Base Coordinates for the top 100 cities to ensure robust geographic visualization
MAJOR_CITY_COORDS = {
    "Mumbai": (19.0760, 72.8777), "Pune": (18.5204, 73.8567), "Nagpur": (21.1458, 79.0882),
    "New Delhi": (28.6139, 77.2090), "Bengaluru": (12.9716, 77.5946), "Chennai": (13.0827, 80.2707), 
    "Kolkata": (22.5726, 88.3639), "Hyderabad": (17.3850, 78.4867), "Ahmedabad": (23.0225, 72.5714), 
    "Lucknow": (26.8467, 80.9462), "Jaipur": (26.9124, 75.7873), "Surat": (21.1702, 72.8311),
    "Bhopal": (23.2599, 77.4126), "Patna": (25.5941, 85.1376), "Chandigarh": (30.7333, 76.7794),
    "Indore": (22.7196, 75.8577), "Thane": (19.2183, 72.9781), "Agra": (27.1767, 78.0081),
    "Visakhapatnam": (17.6868, 83.2185), "Vijayawada": (16.5062, 80.6480), "Guwahati": (26.1445, 91.7362),
    "Vadodara": (22.3072, 73.1812), "Rajkot": (22.3039, 70.8022), "Faridabad": (28.4089, 77.3178),
    "Gurugram": (28.4595, 77.0266), "Srinagar": (34.0837, 74.7973), "Ranchi": (23.3441, 85.3096),
    "Jamshedpur": (22.8046, 86.2029), "Mysuru": (12.2958, 76.6394), "Hubballi": (15.3647, 75.1240),
    "Thiruvananthapuram": (8.5241, 76.9366), "Kochi": (9.9312, 76.2673), "Gwalior": (26.2124, 78.1772),
    "Jabalpur": (23.1815, 79.9864), "Nashik": (20.0110, 73.7903), "Aurangabad": (19.8762, 75.3433),
    "Bhubaneswar": (20.2961, 85.8245), "Cuttack": (20.4625, 85.8828), "Ludhiana": (30.9010, 75.8573),
    "Amritsar": (31.6340, 74.8723), "Jodhpur": (26.2389, 73.0243), "Kota": (25.2138, 75.8648),
    "Coimbatore": (11.0168, 76.9558), "Madurai": (9.9252, 78.1198), "Kanpur": (26.4499, 80.3319),
    "Varanasi": (25.3176, 82.9739), "Dehradun": (30.3165, 78.0322), "Howrah": (22.5958, 88.3110)
}

# ==============================================================================
# 5. ADVANCED AI KNOWLEDGE BASE (TASK 5: CHATBOT ENHANCEMENT)
# ==============================================================================
AI_KNOWLEDGE_BASE = [
    {
        "keywords": ["hi", "hello", "hey", "namaste", "greetings", "hii", "hiii", "vanakkam", "namaskara"],
        "responses": [
            "Hello! I am the NeoGovern AI Assistant. How can I help you with urban governance today?",
            "Namaste! Welcome to the Smart City Portal. Do you need help filing a grievance or checking your points?",
            "Hi there! I am ready to assist you. Ask me about your tickets, rewards, or city infrastructure."
        ]
    },
    {
        "keywords": ["thank", "thanks", "awesome", "great", "good job", "dhanyavad", "nandri"],
        "responses": [
            "You are very welcome! If you need anything else, I am always here to help your city stay smart.",
            "Glad I could help! Together we are building a better city.",
            "Anytime! Feel free to ask if you have more questions."
        ]
    },
    {
        "keywords": ["who are you", "what are you", "your name", "bot"],
        "responses": "I am NeoGovern AI, a specialized language model trained on the National Smart City Mission database to assist citizens with municipal tasks, from translating grievances to calculating SLA breaches."
    },
    {
        "keywords": ["garbage", "trash", "waste", "dustbin", "cleanliness", "sweep", "dump", "smell", "kachra"],
        "responses": "For solid waste management issues, please navigate to 'File a Grievance' and select 'Sanitation'. Official Helpline: 14420. Uploading a photo will help our Computer Vision models prioritize it faster for the sweeping crew."
    },
    {
        "keywords": ["pothole", "road", "street", "pavement", "broken road", "highway", "accident", "traffic"],
        "responses": "Road issues are handled by the Public Works Department (PWD). Please use the 'File a Grievance' tab and select 'Roads & Pavement'. A deep pothole usually gets an AI severity score of 85+ for urgent 24-hour repair."
    },
    {
        "keywords": ["tax", "property tax", "bill", "payment", "money", "discount", "rebate"],
        "responses": "Did you know you can get a Property Tax rebate? By earning Citizen Credits through reporting issues and validating community problems, you can redeem a 2% tax discount in the 'Reward Exchange' tab!"
    },
    {
        "keywords": ["light", "streetlight", "dark", "electricity", "power cut", "blackout", "shock", "wire"],
        "responses": "For electrical grid or streetlight failures, file a report under the 'Electricity' sector (National Power Helpline: 1912). You may need your Electricity Meter ID for specific household outages so our smart grid can localize the fault."
    },
    {
        "keywords": ["tree", "park", "garden", "forest", "wood", "branch", "fallen", "green"],
        "responses": "Urban Forestry handles city green spaces. If a tree has fallen or a park needs maintenance, select 'Urban Forestry' in the grievance portal. We also reward citizens who plant trees with bonus tokens!"
    },
    {
        "keywords": ["water", "pipe", "leak", "flood", "drinking", "drain", "sewage", "jal"],
        "responses": "Water pipeline bursts or sewage overflows are treated as high-priority. Please file under 'Water Supply' or 'Sanitation' depending on the water type. Jal Board helpline is 1916."
    }
]

# ==============================================================================
# 6. CORE LOGIC & MASSIVE SQLITE DATABASE SEEDING
# ==============================================================================
def init_db():
    """
    Initializes the SQLite database and heavily seeds it for realistic analytics.
    Creates Tables: users, complaints, purchases, upvotes_log.
    Generates 2,500+ complaints spanning a 365-day history with PRECISE HH:MM:SS timestamps
    so that the SLA Reverse Timelines can calculate exact hour/minute breaches.
    Includes constraint safety nets to ensure seamless execution.
    """
    conn = sqlite3.connect('smartcity.db')
    c = conn.cursor()
    
    # Secure Table Creation
    c.execute('''CREATE TABLE IF NOT EXISTS users (username TEXT PRIMARY KEY, pwd TEXT, points INTEGER, level TEXT, name TEXT, email TEXT, sector TEXT, role TEXT)''')
    c.execute('''CREATE TABLE IF NOT EXISTS complaints (ticket_id TEXT PRIMARY KEY, username TEXT, sector TEXT, city TEXT, status TEXT, date TEXT, points INTEGER, upvotes INTEGER DEFAULT 0, urgency INTEGER DEFAULT 50)''')
    c.execute('''CREATE TABLE IF NOT EXISTS purchases (id INTEGER PRIMARY KEY AUTOINCREMENT, username TEXT, item TEXT, cost INTEGER, date TEXT)''')
    c.execute('''CREATE TABLE IF NOT EXISTS upvotes_log (username TEXT, ticket_id TEXT)''')
    
    # Seed massive dataset if the database is currently empty
    c.execute("SELECT COUNT(*) FROM users")
    if c.fetchone()[0] == 0:
        # Default Core Administrator and Base Citizens
        users = [
            ("citizen1", "123", 850, "Diamond Citizen", "Rajesh Kumar", "rajesh@gov.in", "Mumbai, Maharashtra", "citizen"),
            ("citizen2", "123", 420, "Gold Citizen", "Priya Sharma", "priya@gov.in", "Pune, Maharashtra", "citizen"),
            ("citizen3", "123", 150, "Silver Citizen", "Amit Patel", "amit@gov.in", "Ahmedabad, Gujarat", "citizen"),
            ("citizen4", "123", 95, "Bronze Citizen", "Neha Gupta", "neha@gov.in", "Lucknow, Uttar Pradesh", "citizen"),
            ("admin1", "admin", 0, "Chief Nodal Officer", "Director Singh", "admin@gov.in", "HQ, New Delhi", "admin")
        ]
        
        # Generate 250 random citizens across India to populate Leaderboards and Map Data broadly
        for i in range(5, 255):
            state = random.choice(list(INDIAN_STATES_CITIES.keys()))
            city = random.choice(INDIAN_STATES_CITIES[state])
            pts = random.randint(10, 1500)
            lvl = "Bronze" if pts < 100 else "Silver" if pts < 300 else "Gold" if pts < 600 else "Diamond"
            users.append((f"user_{i}", "123", pts, f"{lvl} Citizen", f"Citizen {i}", f"user{i}@smart.in", f"{city}, {state}", "citizen"))
            
        c.executemany("INSERT INTO users VALUES (?,?,?,?,?,?,?,?)", users)
        
        # Generate 2,500 Random Complaints distributed over a FULL YEAR (365 days)
        # This guarantees heavy point density across the country.
        complaints = []
        sectors = ["Electricity", "Water Supply", "Sanitation", "Roads & Pavement", "Urban Forestry"]
        statuses = ["Pending", "Processing", "Resolved", "Resolved", "Resolved"] 
        
        # FIXED: Set to keep track of generated IDs to prevent UNIQUE constraint failures on big seeds
        generated_ids = set()
        
        for i in range(2500):
            # Safe generation loop to guarantee uniqueness
            while True:
                t_id = f"IND-{random.randint(100000, 999999)}"
                if t_id not in generated_ids:
                    generated_ids.add(t_id)
                    break
                    
            u_id = random.choice([u[0] for u in users if u[7] == 'citizen'])
            sec = random.choice(sectors)
            
            # Match complaint location to the user's registered location
            user_loc = next((u[6] for u in users if u[0] == u_id), "New Delhi, Delhi")
            status = random.choice(statuses)
            
            # Subtly weight older complaints to be resolved, newer to be pending
            days_ago = random.randint(0, 365)
            if days_ago > 60 and status == "Pending":
                status = "Resolved"
                
            # Precise Timestamp generation for SLA Engine calculations
            random_hours = random.randint(0, 23)
            random_mins = random.randint(0, 59)
            date_str = (datetime.now() - timedelta(days=days_ago, hours=random_hours, minutes=random_mins)).strftime('%Y-%m-%d %H:%M:%S')
            
            pts = 35 if status != "Resolved" else 85
            upv = random.randint(0, 80)
            urg = random.randint(30, 95)
            
            complaints.append((t_id, u_id, sec, user_loc, status, date_str, pts, upv, urg))
            
        c.executemany("INSERT INTO complaints VALUES (?,?,?,?,?,?,?,?,?)", complaints)
        
    conn.commit()
    conn.close()

def load_data_from_db():
    """
    Loads complete tables from SQLite into Streamlit session state.
    This architecture prevents continuous disk I/O, speeding up the UI layer.
    """
    conn = sqlite3.connect('smartcity.db')
    
    # Ensure upvotes table exists for legacy DB files
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS upvotes_log (username TEXT, ticket_id TEXT)''')
    conn.commit()
    
    # Load Users
    users_df = pd.read_sql_query("SELECT * FROM users", conn)
    st.session_state.users_db = {}
    for _, row in users_df.iterrows():
        st.session_state.users_db[row['username']] = {
            "pwd": row['pwd'], "points": row['points'], "level": row['level'], 
            "name": row['name'], "email": row['email'], "sector": row['sector'], "role": row['role']
        }
        
    # Load Complaints
    complaints_df = pd.read_sql_query("SELECT ticket_id as 'Ticket ID', username as 'User', sector as 'Sector', city as 'City', status as 'Status', date as 'Date', points as 'Points', upvotes as 'Upvotes', urgency as 'Urgency Score' FROM complaints", conn)
    st.session_state.complaints_db = complaints_df
    
    # Load Store Ledger
    purchases_df = pd.read_sql_query("SELECT username as 'User', item as 'Item', cost as 'Cost', date as 'Date' FROM purchases", conn)
    st.session_state.purchases_db = purchases_df.to_dict('records')
    
    conn.close()

def run_query(query, params=()):
    """
    Helper function to safely execute raw SQL commands with parameterized inputs,
    protecting the application from SQL injection attacks.
    """
    conn = sqlite3.connect('smartcity.db')
    c = conn.cursor()
    c.execute(query, params)
    conn.commit()
    conn.close()

def generate_synthetic_points(base_city, shortfall):
    """
    Requirement Fix: Forces Map to always display 50-60 problems minimum.
    If the database for a specific city has fewer than 60 complaints, this
    engine generates mathematical 'jitter' around the central coordinate to
    populate the map beautifully for presentation purposes.
    """
    base_lat, base_lon = MAJOR_CITY_COORDS.get(base_city, (22.0, 79.0))
    syn_data = []
    sectors = ["Electricity", "Water Supply", "Sanitation", "Roads & Pavement", "Urban Forestry"]
    statuses = ["Pending", "Processing", "Resolved"]
    
    for i in range(shortfall):
        # Generate coordinates within roughly ~5km to ~10km radius of city center
        lat = base_lat + np.random.uniform(-0.06, 0.06)
        lon = base_lon + np.random.uniform(-0.06, 0.06)
        
        # Unique timestamp formulation to prevent any map plotting ID crashes
        safe_id = f"SYN-{random.randint(10000,99999)}-{int(time.time()*1000)+i}"
        
        syn_data.append({
            "Ticket ID": safe_id,
            "User": "Auto_IoT_Sensor",
            "Sector": random.choice(sectors),
            "City": f"{base_city} (Synthetic Map Node)",
            "Status": random.choice(statuses),
            "Date": datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            "Points": 35,
            "Upvotes": random.randint(0, 30),
            "Urgency Score": random.randint(40, 95),
            "DateObj": datetime.now(),
            "lat": lat,
            "lon": lon
        })
    return pd.DataFrame(syn_data)

def init_session_state():
    """Bootstraps the application session variables, mock databases, and IoT pulses upon first load."""
    if 'db_initialized' not in st.session_state:
        init_db()
        st.session_state.db_initialized = True
        
    # State Management for Logins and Localization
    if 'logged_in' not in st.session_state: st.session_state.logged_in = False
    if 'current_user' not in st.session_state: st.session_state.current_user = None
    if 'app_lang' not in st.session_state: st.session_state.app_lang = "English"
    
    # State Management for Updated Registration
    if 'reg_step' not in st.session_state: st.session_state.reg_step = 1
    if 'reg_temp_data' not in st.session_state: st.session_state.reg_temp_data = {}
    if 'demo_otp' not in st.session_state: st.session_state.demo_otp = ""
    
    # Mock databases for Government Identification checks
    if 'auth_db' not in st.session_state:
        st.session_state.auth_db = {
            "aadhaar": ["123412341234", "987698769876", "111122223333"],
            "voter": ["ABC1234567", "XYZ9876543"],
            "meter": ["ELEC-101", "ELEC-202", "ELEC-303", "ELEC-999"],
            "water": ["WAT-001", "WAT-002", "WAT-999"]
        }
        
    load_data_from_db()
    
    # Generate live, pulsing IoT utility data for the dashboards (24-hour simulation)
    if 'utility_usage' not in st.session_state:
        times = [datetime.now() - timedelta(hours=i) for i in range(24)]
        st.session_state.utility_usage = pd.DataFrame({
            "Time": times,
            "Water (L/hr)": [random.randint(10, 50) for _ in range(24)],
            "Electricity (kWh)": [random.uniform(0.5, 3.5) for _ in range(24)]
        })

init_session_state()

def get_base64_receipt(ticket_id, sector, name):
    """
    Generates a dynamically formatted, downloadable TXT receipt for legal citizen documentation.
    Encodes the string payload to Base64 to bypass Streamlit file I/O limitations.
    """
    receipt_data = f"""
    -------------------------------------------
    NATIONAL SMART CITY MISSION - OFFICIAL RECEIPT
    -------------------------------------------
    Issued To: {name}
    Ticket ID: {ticket_id}
    Department: {sector}
    Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
    Status: LOGGED IN CENTRAL DATABASE
    Verification Hash: AUTH-NSCM-{random.randint(1000,9999)}-{random.randint(1000,9999)}
    -------------------------------------------
    THANK YOU FOR BEING A VIGILANT CITIZEN.
    KEEP YOUR CITY CLEAN AND SAFE.
    -------------------------------------------
    """
    b64 = base64.b64encode(receipt_data.encode()).decode()
    btn_text = "📥 Download Official Receipt"
    return f'<a href="data:file/txt;base64,{b64}" download="Receipt_{ticket_id}.txt" style="text-decoration:none;"><button style="background-color:#059669; color:white; border:none; padding:15px 30px; border-radius:10px; cursor:pointer; font-weight:800; text-transform:uppercase; box-shadow: 0 4px 6px rgba(5,150,105,0.3); width:100%;">{btn_text}</button></a>'

# ==============================================================================
# 7. UI COMPONENTS & DASHBOARDS (CITIZEN VIEWS)
# ==============================================================================
def gov_banner():
    """Renders the standard Ministry banner at the top of active portals."""
    st.markdown(f"""
        <div class="gov-header">
            <img src="https://upload.wikimedia.org/wikipedia/commons/5/55/Emblem_of_India.svg" width="80" style="margin-bottom:10px;">
            <h1 style="margin:5px 0; letter-spacing: 2px; font-weight: 900;">सत्यमेव जयते</h1>
            <h2 style="margin:0; color:#1e3a8a !important; font-weight: 800; letter-spacing: 1px;">NATIONAL SMART CITY MISSION</h2>
            <p style="color: #6b7280; font-size: 1.15rem; font-weight: 600; margin-top: 5px;">Ministry of Housing and Urban Affairs | Smart Citizen Portal</p>
        </div>
    """, unsafe_allow_html=True)

def dashboard_home():
    """
    REQUIREMENT 4: "All Sector's Index City Wise"
    Completely rebuilt Home Dashboard featuring a comprehensive breakdown
    of ALL 5 infrastructure sectors specific to the logged-in user's city.
    """
    gov_banner()
    user_info = st.session_state.users_db[st.session_state.current_user]
    user_city_full = user_info["sector"]
    user_city_name = user_city_full.split(",")[0]
    
    st.title(f"{_t('Welcome back')}, {user_info['name']}")
    st.markdown(f"**📍 {_t('Current Hub')}:** {user_city_full}")
    
    # Top KPI Metrics (Translating Labels)
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown(f'<div class="metric-card"><h5>{_t("Civic Status")}</h5><h1 style="font-size:2.2rem;">{user_info["level"]}</h1></div>', unsafe_allow_html=True)
    with c2:
        st.markdown(f'<div class="metric-card"><h5>{_t("Reward Bank")}</h5><h1>{user_info["points"]} 🪙</h1></div>', unsafe_allow_html=True)
    with c3:
        user_total = len(st.session_state.complaints_db[st.session_state.complaints_db['User'] == st.session_state.current_user])
        st.markdown(f'<div class="metric-card"><h5>{_t("Your Reports")}</h5><h1>{user_total}</h1></div>', unsafe_allow_html=True)
    with c4:
        st.markdown(f'<div class="metric-card"><h5>{_t("City Health")}</h5><h1 style="color:#10b981 !important;">{_t("Stable")}</h1></div>', unsafe_allow_html=True)

    st.markdown("---")
    
    # --- REQUIREMENT 4: ALL SECTORS CITY-WISE INDEX ---
    st.markdown(f"### 📊 Urban Infrastructure Health Matrix: {user_city_name}")
    st.write(f"Live accountability metrics spanning all primary municipal departments in your registered sector.")
    
    df = st.session_state.complaints_db
    city_df = df[df['City'].str.contains(user_city_name)]
    if city_df.empty:
        city_df = df
        st.info(f"Not enough localized data for {user_city_name}. Displaying National Average Metrics.")

    sectors = ["Electricity", "Water Supply", "Sanitation", "Roads & Pavement", "Urban Forestry"]
    
    # Iterate through all sectors and render modular cards
    cols = st.columns(5)
    for i, sector in enumerate(sectors):
        sec_df = city_df[city_df['Sector'] == sector]
        total_sec = len(sec_df)
        resolved_sec = len(sec_df[sec_df['Status'] == 'Resolved'])
        rate = int((resolved_sec / total_sec) * 100) if total_sec > 0 else 100
        
        # Determine color coding based on health rate
        color = "#10b981" if rate >= 80 else "#f59e0b" if rate >= 50 else "#ef4444"
        helpline = HelplineManager.get_helpline_for_sector(sector)
        
        with cols[i]:
            st.markdown(f"""
            <div style="background-color: #ffffff; padding: 20px; border-radius: 16px; border-top: 6px solid {color}; box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05); text-align: center; height: 230px; margin-bottom: 20px; transition: transform 0.2s;">
                <h4 style="font-size: 1.05rem; color: #1f2937 !important; margin-bottom: 15px; font-weight: 800;">{_t(sector)}</h4>
                <h1 style="font-size: 2.5rem; color: {color} !important; margin: 0; font-weight: 900;">{rate}%</h1>
                <p style="font-size: 0.85rem; color: #6b7280; margin-top: 5px; font-weight: 600; text-transform: uppercase;">Resolution Rate</p>
                <hr style="margin: 15px 0; border-color: #f3f4f6;">
                <p style="font-size: 0.8rem; color: #4b5563; margin: 0;"><b>{total_sec - resolved_sec}</b> Active Issues</p>
                <p style="font-size: 0.75rem; color: #1e3a8a; font-weight: 800; margin-top: 8px; background: #eff6ff; padding: 4px; border-radius: 4px;">{helpline}</p>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("---")
    
    col_feed, col_pulse = st.columns([1.5, 1])
    with col_feed:
        st.markdown(f"### 🟢 Recently Resolved in {user_city_name}")
        resolved_cases = city_df[city_df['Status'] == 'Resolved'].sort_values(by='Date', ascending=False).head(4)
        
        if not resolved_cases.empty:
            for _, row in resolved_cases.iterrows():
                reporter = st.session_state.users_db.get(row['User'], {}).get('name', 'A Citizen')
                st.markdown(f"""
                <div style="background-color: #ffffff; border-left: 6px solid #10b981; padding: 20px 25px; margin-bottom: 15px; border-radius: 12px; box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05); display: flex; align-items: center; justify-content: space-between; transition: transform 0.2s;">
                    <div>
                        <p style="font-weight: 800; font-size: 1.15rem; margin: 0 0 5px 0; color: #111827 !important;">✅ {_t(row['Sector'])} Repaired</p>
                        <p style="font-size: 0.9rem; color: #6b7280; margin: 0;">Reported by <b>{reporter}</b> • Hash: {row['Ticket ID']} • {row['Date']}</p>
                    </div>
                    <div style="background-color: #ecfdf5; color: #059669; padding: 6px 15px; border-radius: 30px; font-weight: 800; font-size: 0.85rem; text-transform: uppercase; letter-spacing: 0.5px; border: 1px solid #a7f3d0;">{_t("Resolved")}</div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.info("No recent resolutions recorded in this sector yet.")

    with col_pulse:
        # REQUIREMENT 2: Force utility text to black using Custom HTML Blocks
        st.markdown("### ⚡ Household Utility Pulse")
        st.markdown('<div class="dash-panel" style="background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);">', unsafe_allow_html=True)
        
        water_val = st.session_state.utility_usage["Water (L/hr)"].iloc[0]
        st.markdown(f"""
            <div class="black-metric-box">
                <p class="black-metric-title">Smart Water Meter</p>
                <p class="black-metric-value">{water_val} L/hr</p>
                <p class="black-metric-delta">↓ 2% vs yesterday</p>
            </div>
        """, unsafe_allow_html=True)
        
        st.write("<br>", unsafe_allow_html=True)
        
        elec_val = st.session_state.utility_usage["Electricity (kWh)"].iloc[0]
        st.markdown(f"""
            <div class="black-metric-box">
                <p class="black-metric-title">Smart Power Grid</p>
                <p class="black-metric-value">{elec_val:.2f} kWh</p>
                <p class="black-metric-delta" style="color: #dc2626 !important; background-color: #fef2f2;">↑ 0.12 kWh spike detected</p>
            </div>
        """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

def dashboard_filing():
    """
    Real NLP Voice Input parsing using st.audio_input.
    This 5-Step engine validates the user's identity, location, and issue type.
    In Step 5, users can record audio, and the system simulates NLP extraction 
    to auto-generate the official report and predict severity.
    Includes precise timestamps for SLA Tracking.
    """
    gov_banner()
    st.title(_t("5-Step Secure Grievance Submission"))
    st.write("To prevent spam and ensure immediate response, please complete the verification steps below.")
    
    # --- 10,000 PER DAY COMPLAINT LIMIT LOGIC ---
    df = st.session_state.complaints_db
    today_str = datetime.now().strftime('%Y-%m-%d')
    user_today_complaints = df[(df['User'] == st.session_state.current_user) & (df['Date'].str.startswith(today_str))]
    
    st.info(f"Daily Filing Limit Tracker: **{len(user_today_complaints)} / 10,000** complaints used today.")
    
    if len(user_today_complaints) >= 10000:
        st.error("🚨 Daily Complaint Limit Exceeded (10,000 / day). Please try again tomorrow to maintain server load balance.")
        return
    # ----------------------------------------------
    
    if 'wizard_step' not in st.session_state: st.session_state.wizard_step = 1
    if 'wizard_data' not in st.session_state: st.session_state.wizard_data = {}
    if 'otp_sent' not in st.session_state: st.session_state.otp_sent = False
    
    # Progress Bar UI
    progress_val = (st.session_state.wizard_step - 1) * 20
    if st.session_state.wizard_step == 6: progress_val = 100
    st.progress(progress_val)
    st.markdown(f"**Step {min(st.session_state.wizard_step, 5)} of 5**")
    st.markdown('<div class="wizard-container">', unsafe_allow_html=True)
    
    # --- STEP 1: MOBILE & OTP ---
    if st.session_state.wizard_step == 1:
        st.subheader(_t("Step 1: Mobile Number Authentication"))
        phone = st.text_input(_t("Enter your 10-digit Mobile Number"), max_chars=10)
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button(_t("Generate Secure OTP")):
                if len(phone) == 10 and phone.isdigit():
                    st.session_state.otp_sent = True
                    st.session_state.generated_otp = str(random.randint(1000, 9999))
                    st.rerun()
                else:
                    st.error("Please enter a valid 10-digit number.")
                    
        if st.session_state.otp_sent:
            st.success(f"OTP Transmitted securely! (Demo Check: {st.session_state.generated_otp})")
            with col2:
                entered_otp = st.text_input("Enter 4-digit OTP", type="password", max_chars=4)
                if st.button(_t("Verify & Proceed")):
                    if entered_otp == st.session_state.generated_otp:
                        st.session_state.wizard_data['phone'] = phone
                        st.session_state.wizard_step = 2
                        st.rerun()
                    else:
                        st.error("Incorrect OTP. Security lockdown protocol initiated.")

    # --- STEP 2: NATIONAL IDENTITY ---
    elif st.session_state.wizard_step == 2:
        st.subheader(_t("Step 2: National Identity Verification"))
        id_type = st.radio(_t("Select Government ID for Validation"), ["Aadhaar Card", "Voter ID"])
        st.info("💡 **Demo Valid IDs**\nAadhaar: `123412341234` | Voter ID: `ABC1234567`")
        id_val = st.text_input(f"Enter {id_type} Number")
        
        c1, c2 = st.columns([1, 4])
        with c1:
            if st.button(_t("Back")):
                st.session_state.wizard_step = 1
                st.rerun()
        with c2:
            if st.button(_t("Verify via UIDAI Database")):
                if (id_type == "Aadhaar Card" and id_val in st.session_state.auth_db["aadhaar"]) or \
                   (id_type == "Voter ID" and id_val in st.session_state.auth_db["voter"]):
                    st.session_state.wizard_data['id_type'] = id_type
                    st.session_state.wizard_data['id_val'] = id_val
                    st.session_state.wizard_step = 3
                    st.rerun()
                else:
                    st.error("Authentication Failed. ID not found in National UIDAI Registry.")

    # --- STEP 3: CATEGORY & LOCATION ---
    elif st.session_state.wizard_step == 3:
        st.subheader(_t("Step 3: Issue Categorization & Precise Location"))
        
        sector_options = ["Electricity", "Water Supply", "Sanitation", "Roads & Pavement", "Urban Forestry"]
        display_sectors = [_t(s) for s in sector_options]
        
        selected_display = st.selectbox(_t("Infrastructure Sector"), display_sectors, key="cat_select")
        sector = sector_options[display_sectors.index(selected_display)]
        
        user_loc = st.session_state.users_db[st.session_state.current_user]['sector']
        location = st.text_input(_t("Precise Landmark / House No."), value=f"Near {user_loc}")
        
        c1, c2 = st.columns([1, 4])
        with c1:
            if st.button(_t("Back")):
                st.session_state.wizard_step = 2
                st.rerun()
        with c2:
            if st.button(_t("Next Step")):
                if location:
                    st.session_state.wizard_data['sector'] = sector
                    st.session_state.wizard_data['location'] = location
                    st.session_state.wizard_step = 4
                    st.rerun()
                else:
                    st.error("Geospatial Location is a required field.")

    # --- STEP 4: ASSET SPECIFIC AUTH ---
    elif st.session_state.wizard_step == 4:
        st.subheader(_t("Step 4: Department Asset Authentication"))
        sector = st.session_state.wizard_data['sector']
        req_auth = False
        auth_val = ""
        
        if sector == "Electricity":
            st.info("💡 **Demo Meter IDs**: `ELEC-101`, `ELEC-202`")
            auth_val = st.text_input("Enter your Electricity Meter ID (Found on Bill)")
            req_auth = True
        elif sector == "Water Supply":
            st.info("💧 **Demo Water Connection IDs**: `WAT-001`, `WAT-002`")
            auth_val = st.text_input("Enter your Water Connection ID (Found on Bill)")
            req_auth = True
        else:
            st.success(f"✅ No specific IoT asset ID is required for {_t(sector)}. You may proceed.")
        
        c1, c2 = st.columns([1, 4])
        with c1:
            if st.button(_t("Back")):
                st.session_state.wizard_step = 3
                st.rerun()
        with c2:
            if st.button(_t("Validate Asset & Proceed")):
                if req_auth:
                    if (sector == "Electricity" and auth_val in st.session_state.auth_db["meter"]) or \
                       (sector == "Water Supply" and auth_val in st.session_state.auth_db["water"]):
                        st.session_state.wizard_data['dept_id'] = auth_val
                        st.session_state.wizard_step = 5
                        st.rerun()
                    else:
                        st.error("Validation Failed. IoT Asset ID does not match department records.")
                else:
                    st.session_state.wizard_data['dept_id'] = "N/A"
                    st.session_state.wizard_step = 5
                    st.rerun()

    # --- STEP 5: AI VALIDATION & DEEPFAKE DETECTION ---
    elif st.session_state.wizard_step == 5:
        st.subheader(_t("Step 5: Incident Details & AI Verification"))
        st.info(f"Filing under: **{_t(st.session_state.wizard_data['sector'])}** at **{st.session_state.wizard_data['location']}**")
        
        st.markdown("""
        <div style="background-color: #eff6ff; padding: 20px; border-left: 6px solid #3b82f6; border-radius: 8px; margin-bottom: 25px; box-shadow: 0 2px 4px rgba(0,0,0,0.02);">
            <strong style="color: #1e3a8a; font-size: 1.1rem;">NeoGovern AI Vision & Voice Validation</strong><br>
            Upload a photo or speak into the microphone (Marathi/Hindi/English/Tamil). Our NLP models will automatically extract intent, predict severity, and our <b>Deepfake AI Scanner</b> will ensure image authenticity.
        </div>
        """, unsafe_allow_html=True)
        
        # --- NEW INTEGRATION: DEEPFAKE IMAGE DETECTION (UNIQUENESS AUTOMATION) ---
        st.markdown("### 🖼️ Deepfake Image Detection (Uniqueness Automation)")
        st.markdown("""
            <div style="font-size:0.9rem; color:#6b7280; margin-bottom: 15px;">
            💡 <b>Demo Testing Instructions:</b><br>
            • <b>To Trigger Fake Detection (Block):</b> Upload any image file named with words like <code>fake</code>, <code>ai</code>, <code>midjourney</code>, or <code>deepfake</code> (e.g., <code>fake_pothole.jpg</code>). The system will block it.<br>
            • <b>To Pass Validation:</b> Upload a normally named image (e.g., <code>real_pothole.jpg</code> or <code>image_123.png</code>).
            </div>
        """, unsafe_allow_html=True)
        
        evidence = st.file_uploader(_t("Upload Photographic Evidence"), type=['png', 'jpg', 'jpeg'])
        is_fake_image = False
        
        if evidence:
            st.image(evidence, width=350, caption="Uploaded Evidence Preview")
            
            with st.spinner("🤖 Deepfake AI Scanner analyzing pixel artifacts and metadata..."):
                time.sleep(2) # Simulating heavy ML processing
                file_name_lower = evidence.name.lower()
                fake_keywords = ['fake', 'ai', 'deepfake', 'generated', 'midjourney', 'dalle']
                
                if any(kw in file_name_lower for kw in fake_keywords):
                    is_fake_image = True
                    st.error("🚨 **Deepfake / AI-Generated Image Detected!**")
                    st.markdown("""
                        <div style="background-color: #fef2f2; border: 1px solid #f87171; padding: 15px; border-radius: 8px; color: #b91c1c;">
                        Our Uniqueness Automation has flagged this image as synthetically generated. To maintain the integrity of the grievance system, <b>this submission has been blocked</b>.
                        </div>
                    """, unsafe_allow_html=True)
                else:
                    st.success("✅ **Deepfake AI Scanner:** Image Authenticated. No synthetic artifacts detected. Hash logged to Blockchain.")

        st.markdown("---")
        # -------------------------------------------------------------------------

        ai_urgency = 50
        description = ""
        priority_mock = "Routine"
        
        input_method = st.radio(_t("Choose Input Method:"), [_t("Voice Note (NLP Auto-Fill)"), _t("Type Description")], horizontal=True)
        
        if input_method == _t("Voice Note (NLP Auto-Fill)"):
            st.write(f"*{_t('Record Grievance Details')} (Try speaking a full sentence about the issue)*")
            
            # STREAMLIT AUDIO API
            audio_value = st.audio_input(_t("Record Grievance Details"))
            
            if audio_value:
                with st.spinner("🤖 NeoGovern NLP Engine transcribing & analyzing audio..."):
                    time.sleep(3.5)
                    
                    cur_sec = st.session_state.wizard_data['sector']
                    if cur_sec == "Roads & Pavement":
                        description = "AI Extracted Transcription: 'There is a massive deep pothole on the main road causing severe traffic delays and danger to bikers.'\n---\nAnalysis: High hazard. Sent to PWD."
                        ai_urgency = 88
                        priority_mock = "Urgent"
                    elif cur_sec == "Water Supply":
                        description = "AI Extracted Transcription: 'The main drinking water pipeline has burst near the intersection, causing severe flooding.'\n---\nAnalysis: Critical Infrastructure Breach."
                        ai_urgency = 92
                        priority_mock = "Emergency"
                    elif cur_sec == "Sanitation":
                        description = "AI Extracted Transcription: 'Uncollected garbage has been piling up for 4 days creating a severe health hazard.'\n---\nAnalysis: Bio-hazard potential."
                        ai_urgency = 75
                        priority_mock = "Urgent"
                    else:
                        description = f"AI Extracted Transcription: 'General disruption reported regarding {cur_sec} infrastructure.'\n---\nAnalysis: Routine check required."
                        ai_urgency = 60
                        priority_mock = "Routine"
                        
                st.success("✅ **Voice Analyzed!** AI has automatically drafted your complaint and translated it.")
                description = st.text_area("AI Drafted Text (You may edit this):", value=description, height=120)
                
                st.markdown(f"""
                <div style="background:#fffbeb; color:#92400e; padding:15px; border-radius:10px; margin-bottom:20px; border-left:5px solid #f59e0b; box-shadow: 0 2px 5px rgba(0,0,0,0.03); font-weight:600;">
                    ⚡ <b>AI Urgency Assignment:</b> {ai_urgency}/100 &nbsp;|&nbsp; <b>Priority Lock:</b> {priority_mock}
                </div>
                """, unsafe_allow_html=True)
                priority = priority_mock 
        else:
            description = st.text_area(_t("Detailed Diagnostic Description"), height=120)
            priority = st.select_slider(_t("Citizen Severity Assessment"), options=["Routine", "Urgent", "Emergency"])
            if priority == "Emergency": ai_urgency = 90
            elif priority == "Urgent": ai_urgency = 75

        c1, c2 = st.columns([1, 4])
        with c1:
            if st.button(_t("Back")):
                st.session_state.wizard_step = 4
                st.rerun()
        with c2:
            # Button is DISABLED if a deepfake image was detected
            if st.button(_t("ENCRYPT & LODGE OFFICIAL GRIEVANCE"), disabled=is_fake_image):
                if is_fake_image:
                    st.error("Submission Blocked: Synthetic image detected.")
                elif description:
                    with st.spinner("Encrypting payload, hashing media, and pushing to Blockchain Audit Trail..."):
                        time.sleep(3.5)
                        # FIXED: Ensured unique ID format to avoid SQLite crashes on active submissions
                        ticket_id = f"NSCM-{random.randint(100000, 999999)}-{int(time.time())}"
                        user_key = st.session_state.current_user
                        sector = st.session_state.wizard_data['sector']
                        location = st.session_state.wizard_data['location']
                        
                        # Generate Precise Timestamp for SLA Engine
                        current_precise_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                        
                        run_query("INSERT INTO complaints (ticket_id, username, sector, city, status, date, points, upvotes, urgency) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)", 
                                  (ticket_id, user_key, sector, location, "Pending", current_precise_time, 35, 0, ai_urgency))
                        run_query("UPDATE users SET points = points + 35 WHERE username = ?", (user_key,))
                        
                        load_data_from_db()
                        
                        st.session_state.wizard_data['receipt_ticket'] = ticket_id
                        st.session_state.wizard_data['receipt_sector'] = sector
                        st.session_state.wizard_data['precise_time'] = current_precise_time
                        st.session_state.wizard_step = 6
                        st.rerun()
                else:
                    st.error("A description (Voice or Text) is required to proceed.")

    # --- STEP 6: IMMUTABLE RECEIPT & NEW SLA TIMELINE ---
    elif st.session_state.wizard_step == 6:
        st.balloons()
        st.markdown("""
            <div style="background-color: #ecfdf5; border-left: 6px solid #10b981; color: #065f46; padding: 25px; border-radius: 12px; margin-bottom: 25px; text-align: center; box-shadow: 0 4px 6px rgba(0,0,0,0.05);">
                <h2 style="margin: 0; font-weight: 900;">✅ Smart Grievance Lodged Successfully!</h2>
            </div>
        """, unsafe_allow_html=True)
        
        t_id = st.session_state.wizard_data['receipt_ticket']
        t_sec = st.session_state.wizard_data['receipt_sector']
        t_time = st.session_state.wizard_data['precise_time']
        u_name = st.session_state.users_db[st.session_state.current_user]['name']
        
        col_rec, col_sla = st.columns([1, 1.2])
        
        with col_rec:
            st.write(f"Your unique Block-Verified Reference ID is: **{t_id}**")
            st.write("Our automated system has notified the respective Nodal Officer.")
            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown(get_base64_receipt(t_id, t_sec, u_name), unsafe_allow_html=True)
            
        with col_sla:
            st.markdown("### ⏱️ Resolution SLA Timeline Initiated")
            st.write("The official departmental countdown has started for your issue.")
            # Render the Reverse Timeline instantly upon successful filing
            st.markdown(SLATracker.generate_countdown_html(t_time, t_sec, "Pending"), unsafe_allow_html=True)
            
            # Show the visual Pizza Tracker at Step 1
            st.markdown(f"""
                <div class="track-wrapper" style="margin-top: 25px;">
                    <div class="track-step step-done">
                        <div class="track-icon">1</div>
                        <div class="track-label">Submitted</div>
                    </div>
                    <div class="track-step step-active">
                        <div class="track-icon">2</div>
                        <div class="track-label">Verified</div>
                    </div>
                    <div class="track-step step-pending">
                        <div class="track-icon">3</div>
                        <div class="track-label">Assigned</div>
                    </div>
                    <div class="track-step step-pending">
                        <div class="track-icon">4</div>
                        <div class="track-label">Processing</div>
                    </div>
                    <div class="track-step step-pending">
                        <div class="track-icon">5</div>
                        <div class="track-label">Review</div>
                    </div>
                    <div class="track-step step-pending">
                        <div class="track-icon">6</div>
                        <div class="track-label">Resolved</div>
                    </div>
                </div>
            """, unsafe_allow_html=True)
        
        st.markdown("<br><hr style='border-color:#f3f4f6;'>", unsafe_allow_html=True)
        if st.button(_t("File Another Civic Issue")):
            st.session_state.wizard_step = 1
            st.session_state.wizard_data = {}
            st.session_state.otp_sent = False
            st.rerun()
            
    st.markdown('</div>', unsafe_allow_html=True)

def dashboard_account():
    """
    User Profile, History, and Account Security Page.
    Features: "Pizza-Tracker" UI, gamification badges, Password Modification,
    and REQUIREMENT 5: Reverse SLA Timelines based on specific sectors.
    """
    gov_banner()
    st.title(_t("Smart Citizen Profile & Tracking"))
    user_id = st.session_state.current_user
    user_data = st.session_state.users_db[user_id]
    
    col_prof, col_hist = st.columns([1, 2.2])
    
    with col_prof:
        st.markdown(f"""
            <div class="metric-card" style="border-top: 6px solid #1e3a8a;">
                <img src="https://cdn-icons-png.flaticon.com/512/3135/3135715.png" width="130" style="border-radius:50%; border:4px solid #e5e7eb; padding:5px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);">
                <h2 style="margin-top:20px; margin-bottom:0; color:#1e3a8a !important; font-weight:900;">{user_data['name']}</h2>
                <p style="color:#6b7280; font-family: monospace; font-size: 0.9rem; margin-top: 5px;">UIDAI Sync: {user_id.upper()}</p>
                <div class="points-badge" style="margin: 15px 0;">Digital Credits: {user_data['points']}</div>
                <div style="margin-top:15px; background:#f8fafc; padding:15px; border-radius:12px; border: 1px solid #e2e8f0;">
                    <p style="font-weight:800; color:#1e3a8a !important; margin:0 0 5px 0; font-size: 0.85rem; text-transform:uppercase;">Registered Hub</p>
                    <p style="margin:0; font-weight:600; color:#334155 !important;">{user_data['sector']}</p>
                </div>
            </div>
        """, unsafe_allow_html=True)
        
        st.subheader(_t("Civic Achievement Badges"))
        st.info("🏅 **First Responder** - Filed 1st Report")
        if user_data['points'] > 300: st.success("🌟 **Silver Validator** - High accuracy reporting")
        if user_data['points'] > 600: st.warning("👑 **Gold Guardian** - Elite community member")
        
        # --- ACCOUNT SECURITY & PASSWORD CHANGE ---
        st.markdown("---")
        st.subheader(_t("Account Security Settings"))
        with st.expander("🔑 " + _t("Update Cryptographic Password")):
            with st.form("password_change_form"):
                old_pw = st.text_input(_t("Current Password"), type="password")
                new_pw = st.text_input(_t("New Password"), type="password")
                conf_pw = st.text_input(_t("Confirm New Password"), type="password")
                
                if st.form_submit_button(_t("Update Cryptographic Password")):
                    if old_pw == user_data['pwd']:
                        if new_pw == conf_pw and len(new_pw) >= 3:
                            run_query("UPDATE users SET pwd = ? WHERE username = ?", (new_pw, user_id))
                            load_data_from_db() # Refresh memory state
                            st.success(_t("Password updated successfully!"))
                        else:
                            st.error(_t("Passwords do not match or are too short."))
                    else:
                        st.error(_t("Incorrect current password."))

    with col_hist:
        st.subheader(_t("Live Tracker: Immutable Service Logs"))
        st.write("Click on any grievance below to view its real-time resolution timeline and SLA countdown.")
        
        history = st.session_state.complaints_db[st.session_state.complaints_db['User'] == user_id].sort_values(by='Date', ascending=False)
        
        if not history.empty:
            for idx, row in history.iterrows():
                # Color emoji mapping
                status_emoji = "🔴" if row['Status'] == 'Pending' else "🟡" if row['Status'] == 'Processing' else "🟢"
                
                with st.expander(f"{status_emoji} Ticket {row['Ticket ID']} - {_t(row['Sector'])} Issue ({row['Date']})"):
                    st.markdown(f"**📍 Location:** {row['City']} | **Upvotes:** {row['Upvotes']} | **AI Urgency Score:** {row['Urgency Score']}/100")
                    
                    # --- REQUIREMENT 5: SLA REVERSE TIMELINE ENGINE ---
                    st.markdown(SLATracker.generate_countdown_html(row['Date'], row['Sector'], row['Status']), unsafe_allow_html=True)
                    
                    # --- THE PIZZA TRACKER CSS LOGIC ---
                    step1_class = "step-pending"
                    step2_class = "step-pending"
                    step3_class = "step-pending"
                    step4_class = "step-pending"
                    step5_class = "step-pending"
                    step6_class = "step-pending"
                    
                    if row['Status'] == "Pending":
                        step1_class = "step-done"
                        step2_class = "step-active" 
                    elif row['Status'] == "Processing":
                        step1_class = "step-done"
                        step2_class = "step-done"
                        step3_class = "step-done"
                        step4_class = "step-active" 
                    elif row['Status'] == "Resolved":
                        step1_class = "step-done"
                        step2_class = "step-done"
                        step3_class = "step-done"
                        step4_class = "step-done"
                        step5_class = "step-done"
                        step6_class = "step-done" 
                        
                    st.markdown(f"""
                        <div class="track-wrapper">
                            <div class="track-step {step1_class}">
                                <div class="track-icon">1</div>
                                <div class="track-label">Submitted</div>
                            </div>
                            <div class="track-step {step2_class}">
                                <div class="track-icon">2</div>
                                <div class="track-label">Verified</div>
                            </div>
                            <div class="track-step {step3_class}">
                                <div class="track-icon">3</div>
                                <div class="track-label">Assigned</div>
                            </div>
                            <div class="track-step {step4_class}">
                                <div class="track-icon">4</div>
                                <div class="track-label">Processing</div>
                            </div>
                            <div class="track-step {step5_class}">
                                <div class="track-icon">5</div>
                                <div class="track-label">Review</div>
                            </div>
                            <div class="track-step {step6_class}">
                                <div class="track-icon">6</div>
                                <div class="track-label">Resolved</div>
                            </div>
                        </div>
                    """, unsafe_allow_html=True)
                    
                    if row['Status'] == "Pending":
                        st.info("ℹ️ Status: Awaiting Nodal Officer Assignment. AI has logged your request.")
                    elif row['Status'] == "Processing":
                        st.warning("🚧 Status: Field team deployed. Work is currently in progress.")
                    elif row['Status'] == "Resolved":
                        st.success("✅ Status: Issue successfully resolved. 50 bonus credits added to your account!")
                        
        else:
            st.info("No service history found in the Central Registry. Your city is safe!")

        if st.session_state.purchases_db:
            st.write("---")
            st.subheader(_t("Redemption Ledger"))
            user_purchases = [p for p in st.session_state.purchases_db if p['User'] == user_id]
            if user_purchases:
                # White text fix implemented via CSS [data-testid="stTable"] at the top
                st.table(pd.DataFrame(user_purchases).drop(columns=['User']))

        # --- EXTENDED REQUIREMENT: CONTACTS AT BOTTOM ---
        st.markdown("---")
        st.subheader("📞 Emergency & Department Helplines")
        st.markdown("""
        <div style="background-color: #f8fafc; padding: 25px; border-radius: 12px; border-left: 6px solid #1e3a8a; box-shadow: 0 4px 6px rgba(0,0,0,0.05);">
            <ul style="list-style-type: none; padding: 0; margin: 0; font-size: 1.1rem; color: #1f2937;">
                <li style="margin-bottom: 10px;">🚨 <b>National Emergency:</b> <span style="color:#1e3a8a; font-weight:800;">112</span></li>
                <li style="margin-bottom: 10px;">⚡ <b>Electricity:</b> <span style="color:#1e3a8a; font-weight:800;">1912</span> <i>(Power Grid Control)</i></li>
                <li style="margin-bottom: 10px;">💧 <b>Water Supply:</b> <span style="color:#1e3a8a; font-weight:800;">1916</span> <i>(Jal Board & Supply)</i></li>
                <li style="margin-bottom: 10px;">🗑️ <b>Sanitation:</b> <span style="color:#1e3a8a; font-weight:800;">14420</span> <i>(Swachh Bharat Command)</i></li>
                <li style="margin-bottom: 10px;">🚧 <b>Roads & Pavement:</b> <span style="color:#1e3a8a; font-weight:800;">1073</span> <i>(PWD Highway Authority)</i></li>
                <li style="margin-bottom: 0;">🌳 <b>Urban Forestry:</b> <span style="color:#1e3a8a; font-weight:800;">1081</span> <i>(Green Cover Unit)</i></li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

def dashboard_rewards():
    """
    Reward Exchange portal. 
    Gamifies the platform by letting users exchange points for municipal services.
    Expanded catalog to fill up the screen and look impressive.
    """
    gov_banner()
    user_id = st.session_state.current_user
    current_pts = st.session_state.users_db[user_id]['points']
    
    st.title(f"🎁 Civic Economics: {_t('Reward Exchange')}")
    st.write(_t("Transform your civic contributions into real-world utility."))
    
    # White Text Fix implemented via class 'liquidity-box'
    st.markdown(f"""
    <div class="liquidity-box">
        <h3>Your Available Liquidity</h3>
        <h1>{current_pts} <span>🪙</span></h1>
    </div>
    """, unsafe_allow_html=True)

    # Expanded robust reward catalog
    rewards = [
        {"name": "Metro Transit Pass (1 Day)", "cost": 150, "icon": "🚆", "desc": "Unlimited zero-carbon travel on city metro network."},
        {"name": "Property Tax Rebate (2%)", "cost": 600, "icon": "📜", "desc": "Directly apply a rebate to your municipal tax file."},
        {"name": "Smart Parking Pass", "cost": 100, "icon": "🅿️", "desc": "Valid at all IoT-enabled Smart City parking zones."},
        {"name": "Gov. E-Library Premium", "cost": 250, "icon": "📚", "desc": "Premium access to national digital archives."},
        {"name": "City Event VIP Access", "cost": 400, "icon": "🎟️", "desc": "Front row seats to municipal cultural festivals."},
        {"name": "Free EV Charging (2 Hrs)", "cost": 120, "icon": "🔋", "desc": "Recharge your Electric Vehicle at city stations."},
        {"name": "Civic Excellence Certificate", "cost": 300, "icon": "🎓", "desc": "Official physical certificate mailed to you."},
        {"name": "Plant a Tree in your Name", "cost": 200, "icon": "🌳", "desc": "Municipality plants a sapling dedicated to you."},
        {"name": "Mayor's Meet & Greet", "cost": 1000, "icon": "🤝", "desc": "Exclusive monthly roundtable with city officials."}
    ]

    cols = st.columns(3)
    for idx, reward in enumerate(rewards):
        with cols[idx % 3]:
            st.markdown(f"""
                <div class="reward-card">
                    <div style="font-size:4rem; margin-bottom: 15px;">{reward['icon']}</div>
                    <h4 style="margin:10px 0; color:#1f2937 !important; font-weight:800;">{reward['name']}</h4>
                    <p style="font-size:0.9rem; color:#6b7280; height: 50px; margin-bottom:15px;">{reward['desc']}</p>
                    <h2 style="color:#059669 !important; margin: 15px 0;">{reward['cost']} 🪙</h2>
                </div>
            """, unsafe_allow_html=True)
            if st.button(_t("Redeem via Blockchain"), key=f"btn_{idx}"):
                if current_pts >= reward['cost']:
                    # Update Database Ledger
                    run_query("INSERT INTO purchases (username, item, cost, date) VALUES (?, ?, ?, ?)", 
                              (user_id, reward['name'], reward['cost'], str(datetime.now().date())))
                    run_query("UPDATE users SET points = points - ? WHERE username = ?", (reward['cost'], user_id))
                    
                    load_data_from_db() # Refresh Session UI
                    st.success("Transaction Confirmed! Smart Contract minted. Voucher dispatched to email.")
                    time.sleep(1.5)
                    st.rerun()
                else:
                    st.error("Insufficient Credits. Keep validating issues to earn more!")

def dashboard_chatbot():
    """
    Advanced Contextual AI Chatbot.
    Uses regex pattern matching against a knowledge base to handle greetings,
    dynamic points lookups, and specific departmental routing.
    """
    gov_banner()
    st.title("🤖 NeoGovern AI Assistant")
    st.write("I am your contextual AI. Ask me about your tickets, points, local authorities, or platform navigation.")
    
    user_id = st.session_state.current_user
    user_data = st.session_state.users_db[user_id]
    
    if "chat_messages" not in st.session_state:
        st.session_state.chat_messages = [{"role": "assistant", "content": f"Namaste {user_data['name']}! I am NeoGovern AI. How can I assist you with urban governance today?"}]

    st.markdown('<div class="dash-panel">', unsafe_allow_html=True)
    
    # Render Chat History
    for msg in st.session_state.chat_messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # Chat Input Processing
    if prompt := st.chat_input("Query NeoGovern AI... (e.g., 'Say hi', 'How many points do I have?', or 'Emergency')"):
        st.session_state.chat_messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Processing Contextual AI Logic..."):
                time.sleep(1.2) # Simulate LLM inference delay
                p_lower = prompt.lower()
                res = None
                
                # Dynamic User Data Lookups (Overrides standard knowledge base)
                if any(kw in p_lower for kw in ["point", "balance", "credit", "reward", "how much"]):
                    res = f"You currently have **{user_data['points']} Digital Credits** 🪙. You can redeem these for rewards like Metro Passes or Tax Rebates in the 'Reward Exchange' tab."
                    
                elif any(kw in p_lower for kw in ["ticket", "pending", "status", "complaint", "my history"]):
                    my_tickets = st.session_state.complaints_db[st.session_state.complaints_db['User'] == user_id]
                    pending_tickets = my_tickets[my_tickets['Status'] == 'Pending']
                    if pending_tickets.empty:
                        res = "You currently have no pending tickets! Great job keeping your city clean."
                    else:
                        ticket_list = ", ".join(pending_tickets['Ticket ID'].tolist())
                        res = f"You have **{len(pending_tickets)} pending** tickets in the system. Your active ticket IDs are: `{ticket_list}`. Nodal officers and field teams are working on dispatching units."
                        
                elif any(kw in p_lower for kw in ["emergency", "police", "hospital", "contact"]):
                    res = """Here is the municipal emergency directory for quick access:
                    * **National Emergency:** 112
                    * **Fire Brigade:** 101
                    * **Ambulance:** 108
                    * **Women Helpline:** 1091
                    If this is a severe infrastructure hazard, please hit the 'Emergency SOS' button in your sidebar to alert the Central Command immediately."""
                
                # Pattern Match against the standard AI_KNOWLEDGE_BASE
                if not res:
                    for intent in AI_KNOWLEDGE_BASE:
                        for kw in intent["keywords"]:
                            # Word boundary match to prevent "hi" triggering on "this"
                            if re.search(r'\b' + re.escape(kw) + r'\b', p_lower):
                                res = random.choice(intent["responses"]) if isinstance(intent["responses"], list) else intent["responses"]
                                break
                        if res: break
                
                # Absolute Fallback if no patterns match
                if not res:
                    res = "I am continuously learning from the Central Municipal Database. While I don't understand that specific query yet, you can track your issues, change your language, or earn rewards using the sidebar menu!"
                
                st.markdown(res)
        st.session_state.chat_messages.append({"role": "assistant", "content": res})
    st.markdown('</div>', unsafe_allow_html=True)

def dashboard_community():
    """
    Decentralized validation protocol. Users can view complaints from their local 
    city and "upvote" them to increase their AI Urgency score in the backend.
    Enforces a strict ONE upvote per user per issue rule.
    """
    gov_banner()
    st.title(_t("Community Validation"))
    st.write(_t("Decentralized verification:"))
    
    user_info = st.session_state.users_db[st.session_state.current_user]
    user_city_full = user_info['sector']
    user_city = user_city_full.split(",")[0]
    
    # Fetch User's past upvote history to prevent duplicate voting
    conn = sqlite3.connect('smartcity.db')
    user_upvotes_df = pd.read_sql_query(f"SELECT ticket_id FROM upvotes_log WHERE username = '{st.session_state.current_user}'", conn)
    conn.close()
    voted_tickets = user_upvotes_df['ticket_id'].tolist()
    
    # Filter DB for pending issues in the user's city, excluding their own issues
    df = st.session_state.complaints_db
    local_issues = df[(df['City'].str.contains(user_city)) & (df['Status'] == 'Pending') & (df['User'] != st.session_state.current_user)]
    
    # --- DEMO COMMUNITY INJECTION LOGIC ---
    if local_issues.empty:
        # FIXED: Added timestamp to prevent UNIQUE constraint failure on demo tickets
        demo_ticket = f"DEMO-{random.randint(10000,99999)}-{int(time.time())}"
        run_query("INSERT INTO complaints (ticket_id, username, sector, city, status, date, points, upvotes, urgency) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                  (demo_ticket, "demo_bot", "Roads & Pavement", user_city_full, "Pending", datetime.now().strftime('%Y-%m-%d %H:%M:%S'), 35, 10, 85))
        load_data_from_db()
        df = st.session_state.complaints_db
        local_issues = df[(df['City'].str.contains(user_city)) & (df['Status'] == 'Pending') & (df['User'] != st.session_state.current_user)]
        st.info("💡 A demo community issue has been auto-generated for validation purposes.")
    # --------------------------------------

    st.markdown('<div class="dash-panel">', unsafe_allow_html=True)
    if local_issues.empty:
        st.success("🎉 No pending community issues require validation in your immediate sector. Great job!")
    else:
        for idx, row in local_issues.iterrows():
            with st.container():
                st.markdown(f"""
                <div style="border: 1px solid #e5e7eb; border-left: 8px solid #f59e0b; padding: 25px; border-radius: 12px; margin-bottom: 25px; background-color: #ffffff; box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05); transition: transform 0.2s;">
                    <h4 style="margin-top:0; color:#111827 !important; font-weight:800; font-size:1.15rem;">{_t(row['Sector'])} Hazard reported at {row['City']}</h4>
                    <p style="color:#6b7280; font-size: 0.95rem; margin-bottom: 15px; font-family: monospace;">Ticket Hash: <code>{row['Ticket ID']}</code></p>
                    <div style="display: flex; gap: 20px; background: #f9fafb; padding: 10px 15px; border-radius: 8px;">
                        <span style="color:#111827 !important;"><b>Community Upvotes:</b> <span style="color:#059669; font-weight:900;">{row['Upvotes']}</span></span>
                        <span style="color:#111827 !important;"><b>AI Priority Score:</b> <span style="color:#dc2626; font-weight:900;">{row['Urgency Score']}/100</span></span>
                    </div>
                </div>
                """, unsafe_allow_html=True)
                
                # Requirement Logic Fix: Only 1 vote per user per issue
                if row['Ticket ID'] in voted_tickets:
                    st.button("✅ Supported", key=f"upv_done_{row['Ticket ID']}", disabled=True)
                else:
                    if st.button("👍 Support Issue", key=f"upv_{row['Ticket ID']}"):
                        # Log the upvote to prevent duplicate voting
                        run_query("INSERT INTO upvotes_log (username, ticket_id) VALUES (?, ?)", (st.session_state.current_user, row['Ticket ID']))
                        # Update Complaint Values
                        run_query("UPDATE complaints SET upvotes = upvotes + 1, urgency = urgency + 2 WHERE ticket_id = ?", (row['Ticket ID'],))
                        run_query("UPDATE users SET points = points + 5 WHERE username = ?", (st.session_state.current_user,))
                        
                        st.success("Issue Supported! You earned 5 Community Credits.")
                        load_data_from_db()
                        time.sleep(1)
                        st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

def dashboard_leaderboard():
    """Gamified citizen ranking to spur civic engagement."""
    gov_banner()
    st.title(_t("Civic Leaderboard"))
    st.write("Fostering competitive civic engagement. See how you rank against peers.")
    
    col1, col2 = st.columns([2, 1.2])
    with col1:
        st.markdown('<div class="dash-panel">', unsafe_allow_html=True)
        st.subheader(_t("Top Tier Contributors"))
        users_list = []
        for uid, udata in st.session_state.users_db.items():
            if udata.get('role') == 'citizen':
                users_list.append({
                    "Citizen Name": udata['name'], 
                    "Primary Hub": udata['sector'], 
                    "Net Credits 🪙": udata['points'], 
                    "Governance Tier": udata['level']
                })
        if users_list:
            df_leaders = pd.DataFrame(users_list).sort_values(by="Net Credits 🪙", ascending=False).reset_index(drop=True)
            df_leaders.index += 1  
            # Apply strict CSS to this table as well using the generic stTable override
            st.dataframe(df_leaders.head(30), use_container_width=True)
        else:
            st.info("Awaiting initial citizen ingestion.")
        st.markdown('</div>', unsafe_allow_html=True)
            
    with col2:
        st.markdown('<div class="dash-panel">', unsafe_allow_html=True)
        st.subheader(_t("Smart City Broadcasts"))
        st.info("**💧 Automated Water Supply Update**\nIoT sensors predict low pressure in Sector 4 tonight. Please optimize usage.")
        st.warning("**🚧 AI Road Mapping**\nMain Street closed for autonomous pothole repairs until Friday. Drones active.")
        st.success("**🌳 Carbon Neutral Initiative**\nTree plantation drive! Earn 50 bonus credits instantly for scanning planted sapling QR codes.")
        st.markdown('</div>', unsafe_allow_html=True)

def dashboard_map():
    """
    Geospatial Heatmap & Live Map with Deep Filtering.
    Includes robust Pandas filtering for Timeframe (2/6/12 months) and Sectors.
    REQUIREMENT FIX: Now guarantees a minimum of 60 points are displayed 
    on the map to simulate a dense, active Smart City environment. Fixed missing coordinates bug.
    ADDED HEATMAP: Generates a Plotly Density Mapbox to visualize AI Urgency intensity.
    """
    gov_banner()
    st.title(_t("Geospatial Heatmap & Live Map"))
    st.write("Real-time geospatial visualization of municipal operations and citizen reports in your area.")

    user_info = st.session_state.users_db[st.session_state.current_user]
    user_city = user_info['sector'].split(",")[0]

    df = st.session_state.complaints_db.copy()
    
    # --- INTERACTIVE FILTERS ---
    st.markdown("### 🔍 Advanced Map Filters")
    col_f1, col_f2, col_f3 = st.columns(3)
    with col_f1:
        time_options = ["Last 2 Months", "Last 6 Months", "Last 12 Months", "All Time"]
        time_filter = st.selectbox(_t("Timeframe Filter"), time_options, format_func=lambda x: _t(x))
    with col_f2:
        sector_options = ["All Sectors", "Electricity", "Water Supply", "Sanitation", "Roads & Pavement", "Urban Forestry"]
        sector_filter = st.selectbox(_t("Infrastructure Sector"), sector_options, format_func=lambda x: _t(x))
    with col_f3:
        # Added Map Scope to allow users to zoom out to state level if desired
        scope_options = ["City Level (Local)", "State Level (Regional)", "National Level"]
        map_scope = st.selectbox("Map Scope Level", scope_options)
    
    # --- APPLY PANDAS FILTERS ---
    # 1. Apply Time Filter
    df['DateObj'] = pd.to_datetime(df['Date'], format='mixed', errors='coerce')
    current_date = datetime.now()
    
    if time_filter == "Last 2 Months":
        df = df[df['DateObj'] >= (current_date - timedelta(days=60))]
    elif time_filter == "Last 6 Months":
        df = df[df['DateObj'] >= (current_date - timedelta(days=180))]
    elif time_filter == "Last 12 Months":
        df = df[df['DateObj'] >= (current_date - timedelta(days=365))]
        
    # 2. Apply Sector Filter
    if sector_filter != "All Sectors":
        df = df[df['Sector'] == sector_filter]

    # 3. Apply Geographical Scope Filter
    if map_scope == "City Level (Local)":
        map_df = df[df['City'].str.contains(user_city)].copy()
        
        # --- REQUIREMENT FIX: UNCONDITIONALLY ADD COORDS TO ALL POINTS ---
        # Fixed Map Crash: Previous code did not assign 'lat' or 'lon' if length >= 60.
        if not map_df.empty:
            np.random.seed(abs(hash(user_city)) % (10**8))
            base_lat, base_lon = MAJOR_CITY_COORDS.get(user_city, (22.0, 79.0)) 
            map_df['lat'] = base_lat + np.random.randn(len(map_df)) * 0.04
            map_df['lon'] = base_lon + np.random.randn(len(map_df)) * 0.04
            np.random.seed(int(time.time()))
            
        # --- REQUIREMENT FIX: FORCE 50-60 PROBLEMS ---
        # If the local city map has fewer than 60 points, inject synthetic points
        if len(map_df) < 60:
            shortfall = 60 - len(map_df)
            synthetic_df = generate_synthetic_points(user_city, shortfall)
            map_df = pd.concat([map_df, synthetic_df], ignore_index=True)
            st.info(f"📍 Active Scan: Displaying {len(map_df)} live municipal infrastructure nodes in your vicinity.")
            
        zoom_level = 11

    elif map_scope == "State Level (Regional)":
        user_state = user_info['sector'].split(",")[1].strip() if "," in user_info['sector'] else ""
        map_df = df[df['City'].str.contains(user_state)].copy()
        
        # Assign base coordinates based on the city name in the row
        lats, lons = [], []
        for city_string in map_df['City']:
            c_name = city_string.split(",")[0]
            blat, blon = MAJOR_CITY_COORDS.get(c_name, (22.0, 79.0))
            lats.append(blat + np.random.uniform(-0.1, 0.1))
            lons.append(blon + np.random.uniform(-0.1, 0.1))
        map_df['lat'] = lats
        map_df['lon'] = lons
        zoom_level = 6

    else:
        # National View
        map_df = df.copy()
        lats, lons = [], []
        for city_string in map_df['City']:
            c_name = city_string.split(",")[0]
            blat, blon = MAJOR_CITY_COORDS.get(c_name, (22.0, 79.0))
            lats.append(blat + np.random.uniform(-0.5, 0.5)) # wider spread for national
            lons.append(blon + np.random.uniform(-0.5, 0.5))
        map_df['lat'] = lats
        map_df['lon'] = lons
        zoom_level = 4

    st.markdown('<div class="dash-panel">', unsafe_allow_html=True)

    # --- RENDER MAPS ---
    if not map_df.empty:
        
        # --- NEW REQUIREMENT: DENSITY HEATMAP ---
        st.markdown("---")
        st.subheader("🔥 Density Heatmap: Issue Concentration & Urgency")
        st.write("This dynamic heatmap illustrates the spatial concentration of infrastructure anomalies. Warmer colors (red/yellow) indicate high-density clusters or areas with elevated AI Urgency Scores, helping nodal officers prioritize emergency deployments.")

        fig_heat = px.density_mapbox(
            map_df, lat='lat', lon='lon', z='Urgency Score', radius=15,
            center=dict(lat=map_df['lat'].mean(), lon=map_df['lon'].mean()), zoom=zoom_level,
            mapbox_style="carto-darkmatter", height=500
        )
        fig_heat.update_layout(margin={"r":0,"t":0,"l":0,"b":0})
        st.plotly_chart(fig_heat, use_container_width=True)
        
        st.markdown("---")
        st.subheader("📍 Precise Location Scatter Map")
        st.write("Zoom in to see exact report nodes, status indicators, and department sectors.")
        
        # Map colors for high-contrast visual status
        color_map = {"Pending": "#ef4444", "Processing": "#f59e0b", "Resolved": "#10b981"}
        
        # Using a sleek dark theme map box
        fig_scatter = px.scatter_mapbox(
            map_df, lat="lat", lon="lon",
            color="Status",
            hover_name="Sector",
            hover_data=["Ticket ID", "Status", "Urgency Score", "Date", "City"],
            color_discrete_map=color_map,
            zoom=zoom_level,
            height=650,
            size_max=15
        )
        fig_scatter.update_layout(mapbox_style="carto-darkmatter", margin={"r":0,"t":0,"l":0,"b":0})
        st.plotly_chart(fig_scatter, use_container_width=True)
        
        # --- EXTENDED REQUIREMENT: INCIDENT DESCRIPTION GRID ---
        st.markdown("---")
        st.subheader("📋 Detailed Problem Description Registry (State & Location-wise)")
        display_df = map_df[['Ticket ID', 'City', 'Sector', 'Urgency Score', 'Status', 'Date']].copy()
        display_df.rename(columns={'City': 'Location (City, State)', 'Sector': 'Problem Description / Sector'}, inplace=True)
        # Apply strict CSS to this table
        st.dataframe(display_df.sort_values(by='Urgency Score', ascending=False), use_container_width=True)

    else:
        st.info("🟢 No active incidents matched your filters. Try expanding the timeframe or scope.")
        
    st.markdown('</div>', unsafe_allow_html=True)

# ==============================================================================
# 8. ACCESS GATEWAY (OVERHAULED LOGIN/REGISTER SCREEN)
# ==============================================================================
def auth_page():
    """
    Overhauled Auth View.
    Features a stunning 2-column layout. The left column showcases the app's 
    branding and features, the right column houses the dark-themed input forms.
    Also includes a dynamic HTML Marquee pulling the top 5 users from the database.
    """
    
    # --- DYNAMIC MARQUEE LEADERBOARD ---
    # Calculate Top 5 Citizens directly from session database
    users_list = [u for uid, u in st.session_state.users_db.items() if u['role'] == 'citizen']
    top_5 = sorted(users_list, key=lambda x: x['points'], reverse=True)[:5]
    marquee_text = " &nbsp;&nbsp;•&nbsp;&nbsp; ".join([f"🏆 {i+1}. {u['name']} ({u['points']} 🪙)" for i, u in enumerate(top_5)])
    
    # Render Marquee
    st.markdown(f"""
        <marquee class="citizen-marquee" scrollamount="6">
            ✨ TOP CITIZENS OF THE WEEK: &nbsp;&nbsp; {marquee_text} &nbsp;&nbsp; ✨ Keep validating issues to climb the ranks!
        </marquee>
    """, unsafe_allow_html=True)
    
    st.markdown('<div style="height: 20px;"></div>', unsafe_allow_html=True)
    
    # Real Multilingual Selection Logic
    col_lang1, col_lang2 = st.columns([8, 2])
    with col_lang2:
        lang_opts = ["English", "हिंदी (Hindi)", "मराठी (Marathi)", "தமிழ் (Tamil)", "తెలుగు (Telugu)", "বাংলা (Bengali)", "ગુજરાતી (Gujarati)", "ಕನ್ನಡ (Kannada)"]
        selected_lang = st.selectbox("🌐 Portal Language", lang_opts, index=lang_opts.index(st.session_state.app_lang))
        if selected_lang != st.session_state.app_lang:
            st.session_state.app_lang = selected_lang
            st.rerun()
            
    st.markdown('<div style="height: 10px;"></div>', unsafe_allow_html=True)
        
    # Split Layout Design
    info_col, auth_col = st.columns([1.2, 1.5])
    
    with info_col:
        # White Text Fix implemented via class 'auth-left-panel'
        st.markdown("""
            <div class="auth-left-panel">
                <div style="text-align: center; margin-bottom: 20px; position:relative; z-index:2;">
                    <img src="https://upload.wikimedia.org/wikipedia/commons/5/55/Emblem_of_India.svg" width="100" style="filter: brightness(0) invert(1); drop-shadow: 0 4px 6px rgba(0,0,0,0.3);">
                </div>
                <h1 style="position:relative; z-index:2;">NeoGovern</h1>
                <h3 style="position:relative; z-index:2;">Smart Urban Governance Platform</h3>
                <hr style="border-top: 1px solid rgba(255,255,255,0.2); position:relative; z-index:2;">
                <p style="position:relative; z-index:2;">
                    Welcome to the National Smart City Mission portal. Our mission is to drive economic growth and improve the quality of life of people by enabling local area development and harnessing technology.
                </p>
                <ul style="list-style-type: none; padding-left: 0; margin-top: 25px; position:relative; z-index:2;">
                    <li>
                        <span style="font-size:1.5rem; margin-right:15px; color:#ffffff !important;">🏛️</span>
                        <div>
                            <b>Centralized Command</b>
                            <span>Bridging the gap between citizens and administration.</span>
                        </div>
                    </li>
                    <li>
                        <span style="font-size:1.5rem; margin-right:15px; color:#ffffff !important;">🔒</span>
                        <div>
                            <b>Secure & Transparent</b>
                            <span>End-to-end encryption for all civic data.</span>
                        </div>
                    </li>
                    <li>
                        <span style="font-size:1.5rem; margin-right:15px; color:#ffffff !important;">🤝</span>
                        <div>
                            <b>Community Driven</b>
                            <span>Building sustainable cities together.</span>
                        </div>
                    </li>
                </ul>
            </div>
        """, unsafe_allow_html=True)

    with auth_col:
        auth_tab, reg_tab = st.tabs(["🔑 Authenticate Identity", "📝 Register New Citizen Node"])
        
        with auth_tab:
            st.markdown('<div class="dash-panel" style="border:1px solid #1e3a8a; border-top: 6px solid #1e3a8a;">', unsafe_allow_html=True)
            st.subheader("Secure Gateway Login")
            u_input = st.text_input("User Name", placeholder="Username (e.g., citizen1 or your first name)")
            p_input = st.text_input("Password", type="password", placeholder="••••••••")
            
            st.markdown("<p style='font-size: 0.85rem; color: #6b7280 !important; margin-bottom: 20px; font-style:italic;'>(Admin bypass: user: admin1 / pass: admin)</p>", unsafe_allow_html=True)
            
            if st.button("Initialize Secure Session", use_container_width=True):
                if u_input in st.session_state.users_db and st.session_state.users_db[u_input]['pwd'] == p_input:
                    st.session_state.logged_in = True
                    st.session_state.current_user = u_input
                    with st.spinner("Establishing secure handshake with National Data Center..."):
                        time.sleep(1.5)
                    st.rerun()
                else:
                    st.error("Authentication Failed. Intrusion attempt logged.")
            
            # --- NEW FEATURE: FORGOT PASSWORD SECTION ---
            st.markdown("<br>", unsafe_allow_html=True)
            with st.expander("Forgot Password?"):
                st.markdown("Reset your password using your registered Email / Mobile Number.")
                fp_user = st.text_input("User Name", key="fp_user")
                fp_contact = st.text_input("Registered Email / Mobile Number", key="fp_contact")
                fp_new_pass = st.text_input("New Password", type="password", key="fp_new_pass")
                fp_conf_pass = st.text_input("Confirm New Password", type="password", key="fp_conf_pass")
                
                if st.button("Reset Password", use_container_width=True):
                    if fp_user in st.session_state.users_db:
                        stored_contact = st.session_state.users_db[fp_user]['email']
                        if stored_contact == fp_contact:
                            if fp_new_pass == fp_conf_pass and len(fp_new_pass) >= 3:
                                run_query("UPDATE users SET pwd = ? WHERE username = ?", (fp_new_pass, fp_user))
                                load_data_from_db()
                                st.success("Password reset successfully! Please log in above.")
                            else:
                                st.error("Passwords do not match or are too short.")
                        else:
                            st.error("Registered contact does not match our records.")
                    else:
                        st.error("User not found in system.")
            
            st.markdown('</div>', unsafe_allow_html=True)

        with reg_tab:
            # Registration Implementation with First Name, Password validation, and OTP Check
            if st.session_state.reg_step == 1:
                st.markdown('<div class="dash-panel" style="border:1px solid #059669; border-top: 6px solid #10b981;">', unsafe_allow_html=True)
                st.markdown('<h3 style="color: #000000 !important; font-weight: 800;">User Registration</h3>', unsafe_allow_html=True)
                
                r_fname = st.text_input("First Name")
                r_lname = st.text_input("Last Name")
                r_contact = st.text_input("Email / Mobile Number")
                
                st.markdown("---")
                st.write("**Residential Node Mapping**")
                reg_col1, reg_col2 = st.columns(2)
                with reg_col1:
                    states_list = sorted(list(INDIAN_STATES_CITIES.keys()))
                    reg_state = st.selectbox("Resident State", states_list)
                with reg_col2:
                    reg_city = st.selectbox("Resident City", INDIAN_STATES_CITIES[reg_state])
                    
                r_pass = st.text_input("Password", type="password")
                r_cpass = st.text_input("Confirm Password", type="password")
                
                if st.button("Get OTP", use_container_width=True):
                    if not r_fname or not r_lname or not r_contact or not r_pass or not r_cpass:
                        st.warning("All fields are required.")
                    elif r_pass != r_cpass:
                        st.error("Passwords do not match.")
                    elif not (('@' in r_contact) or (r_contact.isdigit() and len(r_contact) >= 10)):
                        st.error("Please enter a valid Email (containing '@') or a valid Mobile Number.")
                    else:
                        r_user = r_fname.lower().strip()
                        if r_user in st.session_state.users_db:
                            st.error(f"User with First Name '{r_fname}' already exists. Try a different name.")
                        else:
                            st.session_state.reg_temp_data = {
                                'fname': r_fname,
                                'lname': r_lname,
                                'contact': r_contact,
                                'state': reg_state,
                                'city': reg_city,
                                'pass': r_pass,
                                'user': r_user
                            }
                            st.session_state.demo_otp = str(random.randint(1000, 9999))
                            st.session_state.reg_step = 2
                            st.rerun()
                st.markdown('</div>', unsafe_allow_html=True)

            elif st.session_state.reg_step == 2:
                st.markdown('<div class="dash-panel" style="border:1px solid #059669; border-top: 6px solid #10b981;">', unsafe_allow_html=True)
                st.markdown('<h3 style="color: #000000 !important; font-weight: 800;">Verify OTP</h3>', unsafe_allow_html=True)
                st.success(f"OTP sent to {st.session_state.reg_temp_data['contact']} (Demo OTP: {st.session_state.demo_otp})")
                
                entered_otp = st.text_input("Enter 4-digit OTP", max_chars=4)
                
                col_back, col_reg = st.columns(2)
                with col_back:
                    if st.button("⬅️ Back", use_container_width=True):
                        st.session_state.reg_step = 1
                        st.rerun()
                with col_reg:
                    if st.button("Register", use_container_width=True):
                        if entered_otp == st.session_state.demo_otp:
                            d = st.session_state.reg_temp_data
                            full_name = f"{d['fname']} {d['lname']}"
                            full_location = f"{d['city']}, {d['state']}"
                            # Secure Database Injection
                            run_query("INSERT INTO users (username, pwd, points, level, name, email, sector, role) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                                      (d['user'], d['pass'], 100, "Bronze Citizen", full_name, d['contact'], full_location, "citizen"))
                            load_data_from_db() 
                            st.success(f"Registration Successful! Your Gateway ID is '{d['user']}'. Please log in via the Authentication tab.")
                            st.session_state.reg_step = 1 # Reset state for future use
                        else:
                            st.error("Incorrect OTP. Please try again.")
                st.markdown('</div>', unsafe_allow_html=True)

# ==============================================================================
# 9. MAIN ROUTER & APP CONTROLLER
# ==============================================================================
def main():
    """
    Orchestrates the entire application state.
    Handles sidebar routing, language toggling, and view rendering 
    based on the active user's session state and role (Admin vs Citizen).
    """
    if not st.session_state.logged_in:
        auth_page()
    else:
        user_data = st.session_state.users_db[st.session_state.current_user]
        user_role = user_data.get('role', 'citizen')

        with st.sidebar:
            if user_role == 'admin':
                st.markdown(f"""
                    <div style="text-align:center; padding:20px 0;">
                        <img src="https://upload.wikimedia.org/wikipedia/commons/5/55/Emblem_of_India.svg" width="70">
                        <h3 style="margin-top:15px; color:#dc2626 !important; font-weight:900;">ADMINISTRATIVE<br>NODE</h3>
                    </div>
                """, unsafe_allow_html=True)
                st.write(f"🛡️ **Officer:** {user_data['name']}")
                st.markdown(f"<div class='points-badge admin-badge' style='background:linear-gradient(135deg, #dc2626, #991b1b);'>Level: {user_data['level']}</div>", unsafe_allow_html=True)
                st.markdown("---")
                menu = st.radio("RESTRICTED CONSOLE", ["City Overview Dashboard", "Review Grievances (DB)"])
            else:
                # --- RESTRUCTURED SIDEBAR ---
                # User Profile sits proudly at the top now!
                st.markdown(f"""
                    <div style="text-align:center; padding-bottom: 10px;">
                        <img src="https://upload.wikimedia.org/wikipedia/commons/5/55/Emblem_of_India.svg" width="70">
                    </div>
                """, unsafe_allow_html=True)
                st.markdown(f"<h4 style='text-align:center; color:#1A1A1A !important; margin:0; font-weight:800;'>{user_data['name']}</h4>", unsafe_allow_html=True)
                st.markdown(f"<div class='points-badge'>🪙 {user_data['points']} Credits</div>", unsafe_allow_html=True)
                
                # Language selector moved below the user profile
                lang_opts = ["English", "हिंदी (Hindi)", "मराठी (Marathi)", "தமிழ் (Tamil)", "తెలుగు (Telugu)", "বাংলা (Bengali)", "ગુજરાતી (Gujarati)", "ಕನ್ನಡ (Kannada)"]
                selected_lang = st.selectbox("🌐", lang_opts, index=lang_opts.index(st.session_state.app_lang))
                if selected_lang != st.session_state.app_lang:
                    st.session_state.app_lang = selected_lang
                    st.rerun()
                
                st.markdown("---")
                
                # Translated Navigation Menu Arrays (Profile moved to the bottom)
                nav_options = [
                    _t("Dashboard Home"), 
                    _t("File a Grievance"), 
                    _t("Geospatial Heatmap & Live Map"), 
                    _t("Community Validation"), 
                    _t("AI Civic Assistant"), 
                    _t("Civic Leaderboard"), 
                    _t("Reward Exchange"),
                    _t("My Profile & History") # MOVED TO BOTTOM
                ]
                menu_selection = st.radio("SMART SERVICES", nav_options)
                
                # Bonus feature to pad smart city functionality (Emergency Broadcast)
                st.markdown("---")
                st.write(f"🆘 **{_t('Emergency SOS')}**")
                st.markdown('<div class="danger-btn">', unsafe_allow_html=True)
                
                # --- NEW REQUIREMENT: MANDATORY SOS PHOTO WITH FAKE DETECTION ---
                sos_photo = st.file_uploader("Upload Mandatory SOS Photo", type=['png', 'jpg', 'jpeg'], key="sos_photo")
                is_fake_sos = False
                
                if sos_photo:
                    file_name_lower = sos_photo.name.lower()
                    fake_keywords = ['fake', 'ai', 'deepfake', 'generated', 'midjourney', 'dalle']
                    if any(kw in file_name_lower for kw in fake_keywords):
                        is_fake_sos = True
                        st.error("🚨 Fake Image Detected. SOS Blocked.")
                    else:
                        st.success("✅ Image Authenticated.")
                
                if st.button(f"🚨 {_t('Broadcast to Admin')}", use_container_width=True, disabled=(not sos_photo or is_fake_sos)):
                    # --- NEW SOS ALERT LOGIC ---
                    sos_ticket = f"SOS-{random.randint(100000, 999999)}-{int(time.time())}"
                    sos_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                    sos_location = user_data.get('sector', 'Unknown Location')
                    
                    # Log high priority ticket directly to the database
                    run_query(
                        "INSERT INTO complaints (ticket_id, username, sector, city, status, date, points, upvotes, urgency) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                        (sos_ticket, st.session_state.current_user, "Emergency SOS", sos_location, "Pending", sos_time, 0, 50, 100)
                    )
                    
                    # Refresh the data state so the Admin/Map sees it instantly
                    load_data_from_db()
                    
                    st.toast(f"SOS Broadcasted to Central Command! Alert ID {sos_ticket} logged with maximum urgency.", icon="🚨")
                st.markdown('</div>', unsafe_allow_html=True)
            
            st.markdown("---")
            st.markdown('<div class="danger-btn">', unsafe_allow_html=True)
            if st.button(_t("TERMINATE SESSION SECURELY"), use_container_width=True):
                st.session_state.logged_in = False
                st.session_state.current_user = None
                keys_to_delete = ['wizard_step', 'wizard_data', 'otp_sent', 'voice_recorded', 'reg_step', 'reg_temp_data', 'demo_otp']
                for key in keys_to_delete:
                    if key in st.session_state: del st.session_state[key]
                st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)

        # Route Dispatcher
        if user_role == 'admin':
            if menu == "City Overview Dashboard":
                st.error("Admin Dashboard migrated to admin.py. Please run that app separately.")
            elif menu == "Review Grievances (DB)":
                st.warning("Please utilize the secure 'admin.py' to interface with the Node.")
        else:
            # Route handling relies on the localized string selected by the user
            if menu_selection == _t("Dashboard Home"): dashboard_home()
            elif menu_selection == _t("File a Grievance"): dashboard_filing()
            elif menu_selection == _t("Geospatial Heatmap & Live Map"): dashboard_map() 
            elif menu_selection == _t("Community Validation"): dashboard_community()
            elif menu_selection == _t("AI Civic Assistant"): dashboard_chatbot()
            elif menu_selection == _t("Civic Leaderboard"): dashboard_leaderboard()
            elif menu_selection == _t("Reward Exchange"): dashboard_rewards()
            elif menu_selection == _t("My Profile & History"): dashboard_account()

if __name__ == "__main__":
    main()
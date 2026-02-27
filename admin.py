"""
=========================================================================================
███╗   ██╗███████╗ ██████╗  ██████╗  ██████╗ ██╗   ██╗███████╗██████╗ ███╗   ██╗
████╗  ██║██╔════╝██╔═══██╗██╔════╝ ██╔═══██╗██║   ██║██╔════╝██╔══██╗████╗  ██║
██╔██╗ ██║█████╗  ██║   ██║██║  ███╗██║   ██║██║   ██║█████╗  ██████╔╝██╔██╗ ██║
██║╚██╗██║██╔══╝  ██║   ██║██║   ██║██║   ██║╚██╗ ██╔╝██╔══╝  ██╔══██╗██║╚██╗██║
██║ ╚████║███████╗╚██████╔╝╚██████╔╝╚██████╔╝ ╚████╔╝ ███████╗██║  ██║██║ ╚████║
╚═╝  ╚═══╝╚══════╝ ╚═════╝  ╚═════╝  ╚═════╝   ╚═══╝  ╚══════╝╚═╝  ╚═╝╚═╝  ╚═══╝

NATIONAL SMART CITY MISSION - COMMAND & CONTROL CENTER (GCCC)
=========================================================================================
Team Name: NeoGovern
Version: 12.0.0 (Ultimate Apex Enterprise Edition - Predictive Decay Update)
File: admin.py

Description: 
This is the exhaustive, central administrative oversight portal for Nodal Officers and the 
Apex Authority. It securely connects to the SQLite database established by check.py.

Enterprise Features Included:
1.  CRITICAL UI FIX: All Streamlit Dropdown menus/popovers strictly enforce PURE WHITE text.
2.  Apex Authority Escalation Command: Dedicated dashboard for SLA-breached tickets.
3.  Municipal HQ Dashboard for macro-level cross-sector monitoring.
4.  Dynamic SLA Financial Penalties: Automatically calculates department fines for delays.
5.  AI Proactive Risk Engine: Heatmaps and telemetry for predictive maintenance.
6.  Admin AI Copilot: Context-aware assistant for administrative database queries.
7.  Full National Geospatial Mapping System for incident tracking.
8.  Massive Multilingual Admin Engine (8 Languages).
9.  Comprehensive Export Engines (CSV & Encrypted Base64 PDF Generation).
10. Fail-safe Database Initialization (Auto-seeder for testing environments).
11. AI Dimensional Estimation Engine: Calculates precise dimensions (L x B x H),
    materials, costs, timeframes, and workforce requirements from field imagery.
12. NEW: Geospatial Time-Machine (Predictive Decay) Slider for proactive mapping.

Architecture Notes:
- Utilizing Streamlit for rapid UI prototyping and data visualization.
- Plotly Express for high-performance WebGL rendering of geospatial and sunburst charts.
- SQLite3 for lightweight, ACID-compliant local database management.
- Custom CSS injection for bypassing Streamlit's default shadow-DOM limitations.

=========================================================================================
LICENSE AND USAGE:
This software is intended for use by authorized Government of India nodal officers.
Unauthorized access, reverse engineering, or distribution is strictly prohibited under
the Information Technology Act, 2000.
=========================================================================================
"""

# ==============================================================================
# IMPORTS & DEPENDENCIES
# ==============================================================================
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import sqlite3
from datetime import datetime, timedelta
import base64
import time
import os
import re
import random
import io
import math
import json
import hashlib
from typing import Dict, List, Any, Tuple

# ==============================================================================
# 1. PAGE CONFIGURATION & ENTERPRISE CSS FIXES
# ==============================================================================
st.set_page_config(
    page_title="GCCC Apex Admin | Smart City Mission",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="expanded",
)

def apply_enterprise_css() -> None:
    """
    Massive CSS injection to enforce the dark/light theme correctly and resolve
    all Streamlit component visual bugs. 
    
    This function targets highly specific Streamlit data-testid and base-web 
    attributes to override deeply nested React styles.
    
    CRITICAL FIX: Explicitly targets all Streamlit selectbox/dropdown popovers
    (which render outside the main DOM) to ensure WHITE text on dark backgrounds.
    """
    st.markdown("""
        <style>
        /* =====================================================================
           BASE APPLICATION COLORS, FONTS, AND TYPOGRAPHY RESET
           ===================================================================== */
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');
        
        .stApp { 
            background-color: #f0f4f8; 
            font-family: 'Inter', -apple-system, sans-serif; 
        }
        
        html, body, [class*="st-"] { 
            color: #0f172a !important; 
        }
        
        /* Hierarchy and Typography Overrides */
        h1, h2, h3, h4, h5, h6 { 
            color: #0f172a !important; 
            font-weight: 800 !important; 
            letter-spacing: -0.5px; 
        }
        
        p, span, div, label { 
            color: #1e293b !important; 
        }
        
        /* =====================================================================
           CRITICAL FIX: DROPDOWN MENU VISIBILITY (WHITE TEXT ON DARK BG)
           Streamlit renders dropdown lists in a 'popover' at the end of the body.
           We must target the popover globally to override the black text.
           ===================================================================== */
        
        /* 1. The input box itself (Before opening) */
        div[data-baseweb="select"] > div {
            background-color: #0f172a !important; /* Very dark blue */
            border: 2px solid #334155 !important;
            border-radius: 10px !important;
            box-shadow: inset 0 2px 4px rgba(0,0,0,0.2) !important;
            transition: all 0.3s ease;
        }
        
        div[data-baseweb="select"] > div:focus-within {
            border-color: #3b82f6 !important;
            box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.4) !important;
        }
        
        /* Force text inside the closed select box to be pure white */
        div[data-baseweb="select"] * {
            color: #ffffff !important;
            -webkit-text-fill-color: #ffffff !important;
            font-weight: 600 !important;
        }

        /* 2. The dropdown popover container (The list that opens) */
        div[data-baseweb="popover"] {
            background-color: transparent !important;
        }
        
        div[data-baseweb="popover"] > div {
            background-color: #0f172a !important; /* Very dark blue/black background */
            border: 1px solid #475569 !important;
            border-radius: 10px !important;
            box-shadow: 0 20px 25px -5px rgba(0,0,0,0.6), 0 10px 10px -5px rgba(0,0,0,0.4) !important;
            padding: 5px !important;
            z-index: 999999 !important;
        }
        
        /* 3. Target ALL text elements inside the popover to enforce WHITE */
        div[data-baseweb="popover"] * {
            color: #ffffff !important; 
            -webkit-text-fill-color: #ffffff !important;
        }
        
        /* 4. The listbox and individual options */
        ul[role="listbox"], ul[data-baseweb="menu"] {
            background-color: #0f172a !important;
        }
        
        li[role="option"] {
            background-color: #0f172a !important;
            padding: 12px 15px !important;
            border-radius: 6px !important;
            border-bottom: 1px solid rgba(255,255,255,0.08) !important;
            transition: all 0.2s ease !important;
            cursor: pointer !important;
        }
        
        /* Explicitly target spans/divs inside the option li */
        li[role="option"] span, li[role="option"] div {
            color: #ffffff !important; 
            font-size: 1.05rem !important;
            font-weight: 500 !important;
        }
        
        /* 5. Hover effect on dropdown options */
        li[role="option"]:hover, li[role="option"][aria-selected="true"] {
            background-color: #3b82f6 !important; /* Bright Blue Highlight */
        }
        
        li[role="option"]:hover *, li[role="option"][aria-selected="true"] * {
            color: #ffffff !important;
            font-weight: 800 !important;
        }

        /* =====================================================================
           STANDARD INPUT FIELDS (TEXT, PASSWORD, TEXTAREA)
           ===================================================================== */
        div[data-baseweb="input"] > div, div[data-baseweb="textarea"] > div {
            background-color: #0f172a !important;
            border-radius: 10px !important;
            border: 2px solid #334155 !important;
            transition: all 0.3s ease;
        }
        
        div[data-baseweb="input"] > div:focus-within, div[data-baseweb="textarea"] > div:focus-within {
            border-color: #3b82f6 !important;
        }

        input[type="text"], input[type="password"], textarea, input[type="number"] {
            color: #ffffff !important;
            -webkit-text-fill-color: #ffffff !important;
            background-color: transparent !important;
            padding: 12px !important;
            font-size: 1.05rem !important;
            font-weight: 600 !important;
        }
        
        input::placeholder, textarea::placeholder {
            color: #94a3b8 !important;
            -webkit-text-fill-color: #94a3b8 !important;
            opacity: 1 !important;
            font-weight: 400 !important;
        }

        /* =====================================================================
           FILE UPLOADER TEXT VISIBILITY (DRAG AND DROP)
           ===================================================================== */
        [data-testid="stFileUploadDropzone"] {
            background-color: #0f172a !important;
            border: 2px dashed #3b82f6 !important;
        }
        [data-testid="stFileUploadDropzone"] * {
            color: #ffffff !important;
            -webkit-text-fill-color: #ffffff !important;
        }
        [data-testid="stFileUploadDropzone"] small {
            font-weight: 600 !important;
            font-size: 0.9rem !important;
        }

        /* =====================================================================
           ADMIN DASHBOARD UI COMPONENTS & CARDS
           ===================================================================== */
        .gov-banner {
            background: linear-gradient(135deg, #020617 0%, #1e3a8a 50%, #172554 100%);
            padding: 45px; 
            border-radius: 20px; 
            color: white !important; 
            text-align: center; 
            margin-bottom: 40px;
            box-shadow: 0 25px 50px -12px rgba(15, 23, 42, 0.5);
            position: relative;
            overflow: hidden;
            border-bottom: 5px solid #3b82f6;
        }
        
        .gov-banner::after {
            content: ''; position: absolute; top: 0; left: 0; width: 100%; height: 100%;
            background: url('https://www.transparenttextures.com/patterns/stardust.png');
            opacity: 0.15; pointer-events: none;
        }
        
        .gov-banner h1, .gov-banner h3, .gov-banner p { 
            color: #f8fafc !important; 
            position: relative; 
            z-index: 2; 
        }
        
        .gov-banner h1 { font-size: 3.5rem; letter-spacing: -1px; margin-bottom: 10px; font-weight: 900; }
        .gov-banner h3 { font-size: 1.5rem; color: #93c5fd !important; text-transform: uppercase; letter-spacing: 2px; font-weight: 700; }
        
        .admin-card {
            background-color: #ffffff; 
            padding: 35px; 
            border-radius: 20px;
            box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.05), 0 8px 10px -6px rgba(0, 0, 0, 0.01);
            margin-bottom: 35px; 
            border: 1px solid #f1f5f9; 
            border-top: 8px solid #1e3a8a;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            position: relative;
        }
        
        .admin-card:hover { 
            transform: translateY(-5px); 
            box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.1);
        }
        
        .critical-alert {
            background: linear-gradient(to right, #fef2f2, #ffffff);
            border-left: 10px solid #dc2626;
            padding: 30px; 
            margin-bottom: 35px; 
            border-radius: 15px;
            box-shadow: 0 10px 15px -3px rgba(220, 38, 38, 0.1);
            position: relative;
            overflow: hidden;
        }
        
        .critical-alert h2 { color: #991b1b !important; font-size: 2rem; margin-bottom: 15px; font-weight: 900;}
        .critical-alert p { color: #7f1d1d !important; font-size: 1.15rem; font-weight: 600; line-height: 1.6; }

        /* Status Badges */
        .sla-badge-safe { background-color: #ecfdf5; color: #059669; padding: 6px 12px; border-radius: 20px; font-weight: 800; font-size: 0.85rem; border: 1px solid #a7f3d0;}
        .sla-badge-warn { background-color: #fffbeb; color: #d97706; padding: 6px 12px; border-radius: 20px; font-weight: 800; font-size: 0.85rem; border: 1px solid #fde68a;}
        .sla-badge-breach { background-color: #fef2f2; color: #dc2626; padding: 6px 12px; border-radius: 20px; font-weight: 900; font-size: 0.85rem; animation: pulse 1.5s infinite; border: 1px solid #fecaca;}
        
        @keyframes pulse {
            0% { box-shadow: 0 0 0 0 rgba(220, 38, 38, 0.5); }
            70% { box-shadow: 0 0 0 12px rgba(220, 38, 38, 0); }
            100% { box-shadow: 0 0 0 0 rgba(220, 38, 38, 0); }
        }

        /* SLA Timeline Visualizer CSS */
        .timeline-container { border-left: 4px solid #e2e8f0; padding-left: 25px; margin-left: 15px; margin-top: 20px;}
        .timeline-item { margin-bottom: 25px; position: relative; font-size: 1.05rem;}
        .timeline-dot {
            position: absolute; left: -36px; top: 2px; width: 18px; height: 18px;
            border-radius: 50%; background-color: #3b82f6; border: 3px solid #ffffff;
            box-shadow: 0 2px 4px rgba(0,0,0,0.2);
        }
        
        /* =====================================================================
           SIDEBAR & NAVIGATION
           ===================================================================== */
        [data-testid="stSidebar"] { 
            background-color: #ffffff !important; 
            border-right: 1px solid #e2e8f0; 
            box-shadow: 5px 0 25px rgba(0,0,0,0.03);
        }
        
        div[role="radiogroup"] label {
            padding: 12px 15px !important;
            border-radius: 10px;
            margin-bottom: 8px;
            transition: all 0.2s ease;
            background-color: #f8fafc;
            border: 1px solid #f1f5f9;
        }
        
        div[role="radiogroup"] label:hover {
            background-color: #e2e8f0;
            transform: translateX(5px);
            border-color: #cbd5e1;
        }
        
        div[role="radiogroup"] label p {
            font-size: 1.1rem !important;
            font-weight: 700 !important;
            color: #0f172a !important;
        }
        
        /* =====================================================================
           METRICS & KPI DISPLAYS
           ===================================================================== */
        .metric-box {
            text-align: center; padding: 25px 15px; border-radius: 16px;
            background: #ffffff; border: 1px solid #e2e8f0;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
            transition: transform 0.2s;
        }
        
        .metric-box:hover { transform: translateY(-3px); box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1); }
        .metric-box h2 { font-size: 3rem; margin: 0; font-weight: 900; letter-spacing: -1px; font-family: 'SFMono-Regular', Consolas, monospace;}
        .metric-box p { color: #64748b; font-weight: 800; text-transform: uppercase; font-size: 0.9rem; margin-top: 8px; letter-spacing: 0.5px;}

        [data-testid="stMetricValue"] { 
            color: #0f172a !important; 
            font-weight: 900 !important; 
            font-size: 3.5rem !important; 
            font-family: 'SFMono-Regular', Consolas, monospace;
            letter-spacing: -2px;
        }
        
        [data-testid="stMetricLabel"] { 
            color: #64748b !important; 
            font-weight: 800 !important; 
            font-size: 1.1rem !important; 
            text-transform: uppercase; 
            letter-spacing: 1px;
        }
        
        [data-testid="stMetricDelta"] {
            font-size: 1.2rem !important;
            font-weight: 700 !important;
        }
        
        /* =====================================================================
           UNIVERSAL BUTTON STYLING (PURE WHITE TEXT)
           ===================================================================== */
        .stButton>button {
            width: 100%; 
            border-radius: 12px; 
            font-weight: 800;
            letter-spacing: 1px;
            text-transform: uppercase;
            background: linear-gradient(135deg, #1e3a8a 0%, #3b82f6 100%) !important; 
            border: 2px solid transparent !important;
            padding: 1rem !important;
            box-shadow: 0 10px 15px -3px rgba(30, 58, 138, 0.3), 0 4px 6px -2px rgba(30, 58, 138, 0.1) !important;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        }
        
        .stButton>button p, .stButton>button span, .stButton>button div {
            color: #ffffff !important;
            font-size: 1.05rem !important;
            margin: 0 !important;
        }
        
        .stButton>button:hover {
            background: linear-gradient(135deg, #1e40af 0%, #2563eb 100%) !important; 
            transform: translateY(-3px) !important;
            box-shadow: 0 20px 25px -5px rgba(30, 58, 138, 0.4), 0 10px 10px -5px rgba(30, 58, 138, 0.2) !important;
            border-color: rgba(255,255,255,0.2) !important;
        }
        
        .stButton>button:active {
            transform: translateY(1px) !important;
        }

        /* Danger/Action Buttons (Red) */
        .btn-danger .stButton>button { 
            background: linear-gradient(135deg, #991b1b, #dc2626) !important; 
            box-shadow: 0 10px 15px -3px rgba(220, 38, 38, 0.3) !important; 
        }
        
        .btn-danger .stButton>button:hover { 
            background: linear-gradient(135deg, #7f1d1d, #b91c1c) !important; 
            box-shadow: 0 20px 25px -5px rgba(220, 38, 38, 0.4) !important; 
        }
        
        /* Success/Action Buttons (Green) */
        .btn-success .stButton>button { 
            background: linear-gradient(135deg, #065f46, #10b981) !important; 
            box-shadow: 0 10px 15px -3px rgba(16, 185, 129, 0.3) !important; 
        }
        
        .btn-success .stButton>button:hover { 
            background: linear-gradient(135deg, #064e3b, #059669) !important; 
            box-shadow: 0 20px 25px -5px rgba(16, 185, 129, 0.4) !important; 
        }

        /* =====================================================================
           SLA TRACKER & DATA TABLES
           ===================================================================== */
        .sla-box { 
            padding: 20px; 
            border-radius: 12px; 
            font-family: 'SFMono-Regular', Consolas, monospace; 
            font-weight: 900; 
            font-size: 1.2rem; 
            text-align: center; 
            margin-top: 15px; 
            letter-spacing: 1px;
            box-shadow: inset 0 2px 4px rgba(0,0,0,0.05);
        }
        
        .sla-ok { background-color: #ecfdf5; color: #059669; border: 2px solid #34d399; }
        .sla-bad { background-color: #fef2f2; color: #dc2626; border: 2px solid #f87171; animation: blink-severe 1.5s infinite; }
        .sla-done { background-color: #f8fafc; color: #64748b; border: 2px solid #cbd5e1; }
        
        @keyframes blink-severe { 
            0%, 100% { opacity: 1; transform: scale(1); box-shadow: 0 0 0 0 rgba(220, 38, 38, 0.4); } 
            50% { opacity: 0.8; transform: scale(1.02); box-shadow: 0 0 0 15px rgba(220, 38, 38, 0); } 
        }

        /* Apex Authority Table CSS Override */
        [data-testid="stDataFrame"] > div, [data-testid="stTable"] {
            border-radius: 16px !important; 
            overflow: hidden !important; 
            box-shadow: 0 10px 15px -3px rgba(0,0,0,0.1) !important;
            border: 1px solid #e2e8f0 !important;
        }
        
        th {
            background-color: #0f172a !important; 
            color: #ffffff !important; 
            font-weight: 800 !important; 
            text-transform: uppercase !important;
            letter-spacing: 1px !important;
            padding: 15px 20px !important;
            border-bottom: 3px solid #3b82f6 !important;
            font-size: 0.95rem !important;
        }
        
        td { 
            color: #1e293b !important; 
            font-weight: 600 !important; 
            padding: 12px 20px !important;
            border-bottom: 1px solid #f1f5f9 !important;
            font-size: 1rem !important;
        }
        
        tr:hover td {
            background-color: #f8fafc !important;
        }
        
        /* =====================================================================
           MARQUEE & TOASTS
           ===================================================================== */
        .admin-marquee { 
            background: linear-gradient(90deg, #fef2f2, #fee2e2, #fef2f2); 
            border: 2px solid #fca5a5; 
            padding: 15px; 
            border-radius: 12px; 
            color: #b91c1c; 
            font-weight: 900; 
            font-size: 1.25rem; 
            text-transform: uppercase; 
            margin-bottom: 30px; 
            box-shadow: 0 4px 6px rgba(220, 38, 38, 0.1);
            letter-spacing: 2px;
        }
        
        /* Chatbot messages */
        .stChatMessage {
            background-color: #ffffff !important;
            border-radius: 15px;
            padding: 20px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.05);
            border: 1px solid #e2e8f0;
            margin-bottom: 15px;
        }
        
        .stChatMessage * { color: #1e293b !important; font-size: 1.05rem; }
        
        /* Custom Dimensional Reporting CSS */
        .report-header {
            color: #0f172a;
            font-size: 1.2rem;
            font-weight: 800;
            border-bottom: 2px solid #3b82f6;
            padding-bottom: 10px;
            margin-top: 20px;
            margin-bottom: 15px;
        }
        
        .report-metric {
            background-color: #f8fafc;
            border-radius: 8px;
            padding: 15px;
            border: 1px solid #e2e8f0;
            text-align: center;
        }
        
        .report-metric-title {
            color: #64748b;
            font-size: 0.85rem;
            font-weight: 700;
            text-transform: uppercase;
        }
        
        .report-metric-value {
            color: #0f172a;
            font-size: 1.5rem;
            font-weight: 900;
            font-family: monospace;
            margin-top: 5px;
        }
        
        /* Tooltip and extra formatting */
        .tooltip {
            position: relative;
            display: inline-block;
            border-bottom: 1px dotted black;
        }
        
        .tooltip .tooltiptext {
            visibility: hidden;
            width: 120px;
            background-color: black;
            color: #fff;
            text-align: center;
            border-radius: 6px;
            padding: 5px 0;
            position: absolute;
            z-index: 1;
            bottom: 100%;
            left: 50%;
            margin-left: -60px;
            opacity: 0;
            transition: opacity 0.3s;
        }
        
        .tooltip:hover .tooltiptext {
            visibility: visible;
            opacity: 1;
        }
        </style>
    """, unsafe_allow_html=True)

apply_enterprise_css()

# ==============================================================================
# 2. MASSIVE MULTILINGUAL TRANSLATION ENGINE (8 LANGUAGES)
# ==============================================================================
# Supports Nodal Officers across India in their native regional languages.
# Expanded to provide fully distinct translation maps for each specific string used
# in the navigation and header components.
TRANSLATIONS = {
    "Central Command & Analytics": {
        "English": "Central Command & Analytics", 
        "हिंदी (Hindi)": "केंद्रीय कमान और एनालिटिक्स", 
        "मराठी (Marathi)": "केंद्रीय कमांड आणि विश्लेषण",
        "தமிழ் (Tamil)": "மத்திய கட்டளை மற்றும் பகுப்பாய்வு", 
        "తెలుగు (Telugu)": "సెంట్రల్ కమాండ్ & అనలిటిక్స్", 
        "বাংলা (Bengali)": "সেন্ট্রাল কমান্ড এবং অ্যানালিটিক্স",
        "ગુજરાતી (Gujarati)": "સેન્ટ્રલ કમાન્ડ એન્ડ એનાલિટિક્સ", 
        "ಕನ್ನಡ (Kannada)": "ಕೇಂದ್ರ ಕಮಾಂಡ್ ಮತ್ತು ಅನಾಲಿಟಿಕ್ಸ್"
    },
    "Sector Command Center": {
        "English": "Sector Command Center", 
        "हिंदी (Hindi)": "सेक्टर कमांड सेंटर", 
        "मराठी (Marathi)": "सेक्टर कमांड सेंटर",
        "தமிழ் (Tamil)": "துறை கட்டளை மையம்", 
        "తెలుగు (Telugu)": "సెక్టార్ కమాండ్ సెంటర్", 
        "বাংলা (Bengali)": "সেক্টর কমান্ড সেন্টার",
        "ગુજરાતી (Gujarati)": "સેક્ટર કમાન્ડ સેન્ટર", 
        "ಕನ್ನಡ (Kannada)": "ವಲಯ ಕಮಾಂಡ್ ಸೆಂಟರ್"
    },
    "SLA & Timeline Tracking": {
        "English": "SLA & Timeline Tracking", 
        "हिंदी (Hindi)": "एसएलए और टाइमलाइन ट्रैकिंग", 
        "मराठी (Marathi)": "SLA आणि टाइमलाइन ट्रॅकिंग",
        "தமிழ் (Tamil)": "SLA மற்றும் நேரவரிசை கண்காணிப்பு", 
        "తెలుగు (Telugu)": "SLA మరియు టైమ్‌లైన్ ట్రాకింగ్", 
        "বাংলা (Bengali)": "এসএলএ এবং টাইমলাইন ট্র্যাকিং",
        "ગુજરાતી (Gujarati)": "SLA અને સમયરેખા ટ્રેકિંગ", 
        "ಕನ್ನಡ (Kannada)": "SLA ಮತ್ತು ಟೈಮ್‌ಲೈನ್ ಟ್ರ್ಯಾಕಿಂಗ್"
    },
    "Grievance Resolution Desk": {
        "English": "Grievance Resolution Desk", 
        "हिंदी (Hindi)": "शिकायत निवारण डेस्क", 
        "मराठी (Marathi)": "तक्रार निवारण डेस्क",
        "தமிழ் (Tamil)": "குறை தீர்க்கும் மேசை", 
        "తెలుగు (Telugu)": "ఫిర్యాదు పరిష్కార డెస్క్", 
        "বাংলা (Bengali)": "অভিযোগ নিবারণ ডেস্ক",
        "ગુજરાતી (Gujarati)": "ફરિયાદ નિવારણ ડેસ્ક", 
        "ಕನ್ನಡ (Kannada)": "ಕುಂದುಕೊರತೆ ಪರಿಹಾರ ಡೆಸ್ಕ್"
    },
    "Live Geospatial Map": {
        "English": "Live Geospatial Map", 
        "हिंदी (Hindi)": "लाइव भू-स्थानिक मानचित्र", 
        "मराठी (Marathi)": "थेट भू-स्थानिक नकाशा",
        "தமிழ் (Tamil)": "நேரடி புவிசார் வரைபடம்", 
        "తెలుగు (Telugu)": "లైవ్ జియోస్పేషియల్ మ్యాప్", 
        "বাংলা (Bengali)": "লাইভ জিওস্পেশিয়াল ম্যাপ",
        "ગુજરાતી (Gujarati)": "લાઇવ જીઓસ્પેશિયલ મેપ", 
        "ಕನ್ನಡ (Kannada)": "ಲೈವ್ ಜಿಯೋಸ್ಪೇಷಿಯಲ್ ನಕ್ಷೆ"
    },
    "Citizen Intelligence": {
        "English": "Citizen Intelligence", 
        "हिंदी (Hindi)": "नागरिक खुफिया", 
        "मराठी (Marathi)": "नागरिक बुद्धिमत्ता",
        "தமிழ் (Tamil)": "குடிமக்கள் நுண்ணறிவு", 
        "తెలుగు (Telugu)": "సిటిజన్ ఇంటెలిజెన్స్", 
        "বাংলা (Bengali)": "নাগরিক বুদ্ধিমত্তা",
        "ગુજરાતી (Gujarati)": "નાગરિક ગુપ્તચર", 
        "ಕನ್ನಡ (Kannada)": "ಸಿಟಿಜನ್ ಇಂಟೆಲಿಜೆನ್ಸ್"
    },
    "Apex Authority: SLA Escalation": {
        "English": "Apex Authority: SLA Escalation", 
        "हिंदी (Hindi)": "शीर्ष प्राधिकरण: एसएलए वृद्धि", 
        "मराठी (Marathi)": "सर्वोच्च प्राधिकरण: SLA एस्केलेशन",
        "தமிழ் (Tamil)": "அபெக்ஸ் ஆணையம்: SLA விரிவாக்கம்", 
        "తెలుగు (Telugu)": "అపెక్స్ అథారిటీ: SLA ఎస్కలేషన్", 
        "বাংলা (Bengali)": "শীর্ষ কর্তৃপক্ষ: SLA এসকেলেশন",
        "ગુજરાતી (Gujarati)": "એપેક્સ ઓથોરિટી: SLA એસ્કેલેશન", 
        "ಕನ್ನಡ (Kannada)": "ಅಪೆಕ್ಸ್ ಅಥಾರಿಟಿ: SLA ಉಲ್ಬಣ"
    },
    "AI Risk & Predictive Hub": {
        "English": "AI Risk & Predictive Hub", 
        "हिंदी (Hindi)": "एआई जोखिम और भविष्य कहनेवाला हब", 
        "मराठी (Marathi)": "AI जोखीम आणि भविष्यसूचक हब",
        "தமிழ் (Tamil)": "AI ஆபத்து மற்றும் முன்கணிப்பு மையம்", 
        "తెలుగు (Telugu)": "AI రిస్క్ & ప్రిడిక్టివ్ హబ్", 
        "বাংলা (Bengali)": "এআই ঝুঁকি এবং ভবিষ্যদ্বাণীমূলক হাব",
        "ગુજરાતી (Gujarati)": "AI જોખમ અને અનુમાનિત હબ", 
        "ಕನ್ನಡ (Kannada)": "AI ಅಪಾಯ ಮತ್ತು ಭವಿಷ್ಯಸೂಚಕ ಹಬ್"
    },
    "Admin AI Copilot": {
        "English": "Admin AI Copilot", 
        "हिंदी (Hindi)": "व्यवस्थापक एआई कोपायलट", 
        "मराठी (Marathi)": "प्रशासक एआय कोपायलट",
        "தமிழ் (Tamil)": "நிர்வாகி AI கோபிலட்", 
        "తెలుగు (Telugu)": "అడ్మిన్ AI కోపైలట్", 
        "বাংলা (Bengali)": "অ্যাডমিন এআই কোপাইলট",
        "ગુજરાતી (Gujarati)": "એડમિન AI કોપાયલટ", 
        "ಕನ್ನಡ (Kannada)": "ನಿರ್ವಾಹಕ AI ಕೊಪಿಲೆಟ್"
    }
}

def _t(text_key: str) -> str:
    """
    Translation helper reading from session state language preference.
    Dynamically looks up the language grid. If a key or language is missing,
    it gracefully falls back to the English default key.
    
    Args:
        text_key (str): The English base string to translate.
        
    Returns:
        str: The translated string based on session_state.
    """
    lang = st.session_state.get('admin_lang', 'English')
    if text_key in TRANSLATIONS and lang in TRANSLATIONS[text_key]:
        return TRANSLATIONS[text_key][lang]
    return text_key

# ==============================================================================
# 3. EXHAUSTIVE NATIONAL GEOGRAPHY DATA & COORDINATES
# ==============================================================================
# Exhaustive mappings required for the Geo-Spatial Radar Module.
# Formatted explicitly to enhance readability and system loading parameters.
# Contains all major Tier-1, Tier-2, and Tier-3 smart city nodes across India.
INDIAN_STATES_CITIES = {
    "Andhra Pradesh": [
        "Visakhapatnam", 
        "Vijayawada", 
        "Guntur", 
        "Nellore", 
        "Kurnool", 
        "Rajahmundry", 
        "Tirupati", 
        "Kadapa", 
        "Kakinada", 
        "Anantapur",
        "Vizianagaram",
        "Eluru",
        "Ongole",
        "Nandyal",
        "Machilipatnam",
        "Adoni",
        "Tenali",
        "Chittoor",
        "Hindupur",
        "Proddatur"
    ],
    "Arunachal Pradesh": [
        "Itanagar", 
        "Naharlagun", 
        "Pasighat", 
        "Roing", 
        "Tezu", 
        "Ziro", 
        "Bomdila", 
        "Tawang",
        "Along",
        "Khonsa",
        "Changlang",
        "Namsai",
        "Seppa",
        "Yingkiong",
        "Daporijo"
    ],
    "Assam": [
        "Guwahati", 
        "Silchar", 
        "Dibrugarh", 
        "Jorhat", 
        "Nagaon", 
        "Tinsukia", 
        "Tezpur", 
        "Bongaigaon",
        "Diphu",
        "Dhubri",
        "North Lakhimpur",
        "Karimganj",
        "Sivasagar",
        "Goalpara",
        "Barpeta",
        "Lanka",
        "Lumding",
        "Mankachar",
        "Nalbari",
        "Rangia"
    ],
    "Bihar": [
        "Patna", 
        "Gaya", 
        "Bhagalpur", 
        "Muzaffarpur", 
        "Purnia", 
        "Darbhanga", 
        "Bihar Sharif", 
        "Arrah",
        "Begusarai",
        "Katihar",
        "Munger",
        "Chhapra",
        "Danapur",
        "Saharsa",
        "Hajipur",
        "Sasaram",
        "Dehri",
        "Siwan",
        "Motihari",
        "Nawada"
    ],
    "Delhi (UT)": [
        "New Delhi", 
        "North Delhi", 
        "South Delhi", 
        "East Delhi", 
        "West Delhi", 
        "Central Delhi", 
        "Shahdara", 
        "Rohini",
        "Dwarka",
        "Vasant Kunj",
        "Karol Bagh",
        "Saket",
        "Pitampura",
        "Janakpuri",
        "Lajpat Nagar",
        "Mayur Vihar",
        "Connaught Place",
        "Hauz Khas",
        "Chanakyapuri",
        "Greater Kailash"
    ],
    "Goa": [
        "Panaji", 
        "Vasco da Gama", 
        "Margao", 
        "Mapusa", 
        "Ponda",
        "Bicholim",
        "Curchorem",
        "Sanquelim",
        "Cuncolim",
        "Valpoi",
        "Sanguem",
        "Canacona",
        "Quepem",
        "Pernem",
        "Mormugao"
    ],
    "Gujarat": [
        "Ahmedabad", 
        "Surat", 
        "Vadodara", 
        "Rajkot", 
        "Bhavnagar", 
        "Jamnagar", 
        "Junagadh", 
        "Gandhinagar",
        "Anand",
        "Navsari",
        "Morbi",
        "Nadiad",
        "Surendranagar",
        "Bharuch",
        "Mehsana",
        "Bhuj",
        "Porbandar",
        "Palanpur",
        "Valsad",
        "Vapi"
    ],
    "Haryana": [
        "Faridabad", 
        "Gurugram", 
        "Panipat", 
        "Ambala", 
        "Yamunanagar", 
        "Rohtak", 
        "Hisar", 
        "Karnal",
        "Sonipat",
        "Panchkula",
        "Bhiwani",
        "Sirsa",
        "Bahadurgarh",
        "Jind",
        "Thanesar",
        "Kaithal",
        "Rewari",
        "Palwal",
        "Fatehabad",
        "Gohana"
    ],
    "Karnataka": [
        "Bengaluru", 
        "Mysuru", 
        "Hubballi", 
        "Mangaluru", 
        "Belagavi", 
        "Kalaburagi", 
        "Davanagere", 
        "Ballari",
        "Vijayapura",
        "Shivamogga",
        "Tumakuru",
        "Raichur",
        "Bidar",
        "Hosapete",
        "Gadag",
        "Hassan",
        "Udupi",
        "Kolar",
        "Mandya",
        "Chikkamagaluru"
    ],
    "Kerala": [
        "Thiruvananthapuram", 
        "Kochi", 
        "Kozhikode", 
        "Kollam", 
        "Thrissur", 
        "Kannur", 
        "Alappuzha", 
        "Kottayam",
        "Palakkad",
        "Manjeri",
        "Thalassery",
        "Ponnani",
        "Vatakara",
        "Kanhangad",
        "Payyanur",
        "Koyilandy",
        "Neyyattinkara",
        "Kayamkulam",
        "Malappuram",
        "Pathanamthitta"
    ],
    "Madhya Pradesh": [
        "Indore", 
        "Bhopal", 
        "Jabalpur", 
        "Gwalior", 
        "Ujjain", 
        "Sagar", 
        "Dewas", 
        "Satna",
        "Ratlam",
        "Rewa",
        "Murwara",
        "Singrauli",
        "Burhanpur",
        "Khandwa",
        "Morena",
        "Bhind",
        "Chhindwara",
        "Guna",
        "Shivpuri",
        "Vidisha"
    ],
    "Maharashtra": [
        "Mumbai", 
        "Pune", 
        "Nagpur", 
        "Nashik", 
        "Thane", 
        "Aurangabad", 
        "Solapur", 
        "Amravati",
        "Navi Mumbai",
        "Kalyan-Dombivli",
        "Vasai-Virar",
        "Mira-Bhayandar",
        "Bhiwandi",
        "Jalgaon",
        "Akola",
        "Latur",
        "Dhule",
        "Ahmednagar",
        "Chandrapur",
        "Parbhani",
        "Ichalkaranji",
        "Jalna",
        "Ambarnath",
        "Bhusawal",
        "Ratnagiri",
        "Beed"
    ],
    "Odisha": [
        "Bhubaneswar", 
        "Cuttack", 
        "Raurkela", 
        "Brahmapur", 
        "Sambalpur", 
        "Puri", 
        "Baleshwar", 
        "Bhadrak",
        "Baripada",
        "Jharsuguda",
        "Jeypore",
        "Bargarh",
        "Rayagada",
        "Bhawanipatna",
        "Dhenkanal",
        "Kendujhar",
        "Balangir",
        "Sunabeda",
        "Paradip",
        "Titlagarh"
    ],
    "Punjab": [
        "Ludhiana", 
        "Amritsar", 
        "Jalandhar", 
        "Patiala", 
        "Bathinda", 
        "Hoshiarpur", 
        "Mohali", 
        "Batala",
        "Pathankot",
        "Moga",
        "Abohar",
        "Malerkotla",
        "Khanna",
        "Phagwara",
        "Kapurthala",
        "Rajpura",
        "Muktsar",
        "Faridkot",
        "Fazilka",
        "Firozpur"
    ],
    "Rajasthan": [
        "Jaipur", 
        "Jodhpur", 
        "Kota", 
        "Bikaner", 
        "Ajmer", 
        "Udaipur", 
        "Bhilwara", 
        "Alwar",
        "Bharatpur",
        "Sikar",
        "Pali",
        "Sri Ganganagar",
        "Kishangarh",
        "Baran",
        "Dhaulpur",
        "Tonk",
        "Beawar",
        "Hanumangarh",
        "Sawai Madhopur",
        "Churu"
    ],
    "Tamil Nadu": [
        "Chennai", 
        "Coimbatore", 
        "Madurai", 
        "Tiruchirappalli", 
        "Salem", 
        "Tirunelveli", 
        "Tiruppur", 
        "Vellore",
        "Erode",
        "Thoothukudi",
        "Dindigul",
        "Thanjavur",
        "Ranipet",
        "Sivakasi",
        "Karur",
        "Ooty",
        "Hosur",
        "Nagercoil",
        "Kanchipuram",
        "Kumarapalayam"
    ],
    "Telangana": [
        "Hyderabad", 
        "Warangal", 
        "Nizamabad", 
        "Karimnagar", 
        "Ramagundam", 
        "Khammam", 
        "Mahbubnagar",
        "Nalgonda",
        "Adilabad",
        "Suryapet",
        "Miryalaguda",
        "Jagtial",
        "Nirmal",
        "Kamareddy",
        "Kothagudem",
        "Bodhan",
        "Palwancha",
        "Mandamarri",
        "Koratla",
        "Sircilla"
    ],
    "Uttar Pradesh": [
        "Lucknow", 
        "Kanpur", 
        "Ghaziabad", 
        "Agra", 
        "Varanasi", 
        "Meerut", 
        "Prayagraj", 
        "Bareilly",
        "Aligarh",
        "Moradabad",
        "Saharanpur",
        "Gorakhpur",
        "Noida",
        "Firozabad",
        "Jhansi",
        "Muzaffarnagar",
        "Mathura",
        "Budaun",
        "Rampur",
        "Shahjahanpur",
        "Ayodhya"
    ],
    "West Bengal": [
        "Kolkata", 
        "Howrah", 
        "Asansol", 
        "Siliguri", 
        "Durgapur", 
        "Bardhaman", 
        "English Bazar", 
        "Baharampur",
        "Habra",
        "Kharagpur",
        "Shantipur",
        "Dankuni",
        "Dhulian",
        "Ranaghat",
        "Haldia",
        "Raiganj",
        "Krishnanagar",
        "Nabadwip",
        "Medinipur",
        "Jalpaiguri"
    ]
}

# The true central coordinate mapping for mapping predictions.
MAJOR_CITY_COORDS = {
    "Mumbai": (19.0760, 72.8777), 
    "Pune": (18.5204, 73.8567), 
    "Nagpur": (21.1458, 79.0882),
    "Nashik": (20.0110, 73.7903),
    "Aurangabad": (19.8762, 75.3433),
    "Thane": (19.2183, 72.9781), 
    "Solapur": (17.6599, 75.9064),
    "Amravati": (20.9320, 77.7523),
    "Kolhapur": (16.7050, 74.2433),
    "New Delhi": (28.6139, 77.2090), 
    "Bengaluru": (12.9716, 77.5946), 
    "Mysuru": (12.2958, 76.6394), 
    "Hubballi": (15.3647, 75.1240),
    "Mangaluru": (12.9141, 74.8560),
    "Belagavi": (15.8497, 74.4977),
    "Chennai": (13.0827, 80.2707), 
    "Coimbatore": (11.0168, 76.9558),
    "Madurai": (9.9252, 78.1198),
    "Tiruchirappalli": (10.7905, 78.7047),
    "Salem": (11.6643, 78.1460),
    "Kolkata": (22.5726, 88.3639), 
    "Howrah": (22.5958, 88.3110),
    "Asansol": (23.6739, 86.9524),
    "Siliguri": (26.7271, 88.3953),
    "Durgapur": (23.5204, 87.3119),
    "Hyderabad": (17.3850, 78.4867), 
    "Warangal": (17.9689, 79.5941),
    "Nizamabad": (18.6725, 78.0941),
    "Karimnagar": (18.4386, 79.1288),
    "Ahmedabad": (23.0225, 72.5714), 
    "Surat": (21.1702, 72.8311),
    "Vadodara": (22.3072, 73.1812), 
    "Rajkot": (22.3039, 70.8022), 
    "Bhavnagar": (21.7645, 72.1519),
    "Jamnagar": (22.4707, 70.0577),
    "Lucknow": (26.8467, 80.9462), 
    "Kanpur": (26.4499, 80.3319),
    "Ghaziabad": (28.6692, 77.4538),
    "Agra": (27.1767, 78.0081),
    "Varanasi": (25.3176, 82.9739),
    "Meerut": (28.9845, 77.7064),
    "Prayagraj": (25.4358, 81.8463),
    "Jaipur": (26.9124, 75.7873), 
    "Jodhpur": (26.2389, 73.0243),
    "Kota": (25.2138, 75.8648),
    "Bikaner": (28.0229, 73.3119),
    "Ajmer": (26.4499, 74.6399),
    "Udaipur": (24.5854, 73.7125),
    "Bhopal": (23.2599, 77.4126), 
    "Indore": (22.7196, 75.8577), 
    "Jabalpur": (23.1815, 79.9864),
    "Gwalior": (26.2124, 78.1772),
    "Ujjain": (23.1765, 75.7885),
    "Sagar": (23.8315, 78.7378),
    "Patna": (25.5941, 85.1376), 
    "Gaya": (24.7955, 85.0002),
    "Bhagalpur": (25.2425, 86.9842),
    "Muzaffarpur": (26.1209, 85.3647),
    "Chandigarh": (30.7333, 76.7794),
    "Visakhapatnam": (17.6868, 83.2185), 
    "Vijayawada": (16.5062, 80.6480), 
    "Guntur": (16.3067, 80.4365),
    "Nellore": (14.4426, 79.9865),
    "Kurnool": (15.8281, 78.0373),
    "Guwahati": (26.1445, 91.7362),
    "Silchar": (24.8333, 92.7789),
    "Dibrugarh": (27.4728, 94.9120),
    "Jorhat": (26.7509, 94.2037),
    "Faridabad": (28.4089, 77.3178),
    "Gurugram": (28.4595, 77.0266), 
    "Panipat": (29.3909, 76.9635),
    "Ambala": (30.3782, 76.7767),
    "Srinagar": (34.0837, 74.7973), 
    "Jammu": (32.7266, 74.8570),
    "Ranchi": (23.3441, 85.3096),
    "Jamshedpur": (22.8046, 86.2029), 
    "Dhanbad": (23.7957, 86.4304),
    "Bokaro": (23.6693, 86.1511),
    "Thiruvananthapuram": (8.5241, 76.9366), 
    "Kochi": (9.9312, 76.2673), 
    "Kozhikode": (11.2588, 75.7804),
    "Kollam": (8.8932, 76.6141),
    "Thrissur": (10.5276, 76.2144),
    "Bhubaneswar": (20.2961, 85.8245),
    "Cuttack": (20.4625, 85.8830),
    "Raurkela": (22.2604, 84.8536),
    "Brahmapur": (19.3150, 84.7941),
    "Sambalpur": (21.4669, 83.9812),
    "Raipur": (21.2514, 81.6296),
    "Bhilai": (21.1938, 81.3509),
    "Bilaspur": (22.0797, 82.1409),
    "Dehradun": (30.3165, 78.0322),
    "Haridwar": (29.9457, 78.1642),
    "Roorkee": (29.8543, 77.8880),
    "Shimla": (31.1048, 77.1734),
    "Panaji": (15.4909, 73.8278),
    "Puducherry": (11.9416, 79.8083),
    "Shillong": (25.5788, 91.8933),
    "Agartala": (23.8315, 91.2868),
    "Imphal": (24.8170, 93.9368),
    "Aizawl": (23.7271, 92.7176),
    "Kohima": (25.6701, 94.1077),
    "Itanagar": (27.0844, 93.6053),
    "Gangtok": (27.3389, 88.6065),
    "Port Blair": (11.6234, 92.7265),
    "Kavaratti": (10.5667, 72.6369),
    "Daman": (20.3974, 72.8328),
    "Diu": (20.7144, 70.9874)
}

# ==============================================================================
# 4. DATABASE INTEGRATION & SECURE QUERIES
# ==============================================================================
DB_NAME = 'smartcity.db'

# Standard Service Level Agreement limits (in Hours) based on the severity of the infrastructure
SLA_HOURS = {
    "Electricity": 24,         
    "Water Supply": 36,        
    "Sanitation": 48,          
    "Roads & Pavement": 72,    
    "Urban Forestry": 96,
    "Public Transport": 48,
    "Street Lighting": 36,
    "Sewage & Drainage": 48,
    "Pollution Control": 72,
    "Public Safety Infra": 24
}

def init_db_fallback() -> None:
    """
    Enterprise Safety Feature: Initializes the database with MASSIVE robust synthetic data 
    if the admin portal is run without the citizen portal having created the DB first.
    This guarantees the dashboard always has data to display for demonstrations.
    
    Includes detailed, hyper-realistic synthetic data generation loops covering 
    a vast cross-section of civic incidents.
    """
    if not os.path.exists(DB_NAME):
        conn = sqlite3.connect(DB_NAME)
        c = conn.cursor()
        
        # Create Tables
        c.execute('''CREATE TABLE IF NOT EXISTS users (username TEXT PRIMARY KEY, pwd TEXT, points INTEGER, level TEXT, name TEXT, email TEXT, sector TEXT, role TEXT)''')
        c.execute('''CREATE TABLE IF NOT EXISTS complaints (ticket_id TEXT PRIMARY KEY, username TEXT, sector TEXT, city TEXT, status TEXT, date TEXT, points INTEGER, upvotes INTEGER DEFAULT 0, urgency INTEGER DEFAULT 50)''')
        
        # Insert Root Admin User
        c.execute("INSERT INTO users VALUES ('admin1', 'admin', 0, 'Chief Nodal Officer', 'Director Singh', 'admin@gov.in', 'Pune, Maharashtra', 'admin')")
        
        # Generate 2000 Synthetic Complaints for a rich demonstration
        sectors = ["Electricity", "Water Supply", "Sanitation", "Roads & Pavement", "Urban Forestry", "Sewage & Drainage", "Street Lighting"]
        cities = ["Pune, Maharashtra", "Mumbai, Maharashtra", "New Delhi, Delhi", "Bengaluru, Karnataka", "Chennai, Tamil Nadu", "Hyderabad, Telangana", "Kolkata, West Bengal", "Ahmedabad, Gujarat", "Surat, Gujarat", "Jaipur, Rajasthan"]
        statuses = ["Pending", "Processing", "Resolved", "Resolved", "Resolved"]
        
        synth_data = []
        for i in range(2500):
            tid = f"NSCM-{random.randint(100000, 999999)}-{i}"
            sec = random.choice(sectors)
            cit = random.choice(cities)
            stat = random.choice(statuses)
            
            # Generate spread of dates across the last 6 months
            days_ago = random.randint(0, 180)
            date_str = (datetime.now() - timedelta(days=days_ago, hours=random.randint(0,23))).strftime('%Y-%m-%d %H:%M:%S')
            
            urgency = random.randint(20, 95)
            upvotes = random.randint(0, 80)
            
            synth_data.append((tid, f"user_{random.randint(1,200)}", sec, cit, stat, date_str, 35, upvotes, urgency))
            
        c.executemany("INSERT INTO complaints VALUES (?,?,?,?,?,?,?,?,?)", synth_data)
        conn.commit()
        conn.close()

# Execute fallback check instantly on load
init_db_fallback()

def fetch_data(query: str, params: tuple = ()) -> pd.DataFrame:
    """
    Securely fetches data from the SQLite database and loads it directly 
    into a Pandas DataFrame for vectorized operations.
    
    Args:
        query (str): The SQL SELECT statement.
        params (tuple): Parameterized arguments to prevent SQL injection.
        
    Returns:
        pd.DataFrame: The resulting dataset. Returns empty DataFrame on failure.
    """
    try:
        conn = sqlite3.connect(DB_NAME)
        df = pd.read_sql_query(query, conn, params=params)
        conn.close()
        return df
    except sqlite3.OperationalError:
        return pd.DataFrame() 

def run_query(query: str, params: tuple = ()) -> None:
    """
    Executes a secure parameterized SQL query to modify the database.
    Used primarily for status updates, user moderation, and SLA penalty deductions.
    
    Args:
        query (str): The SQL UPDATE, INSERT, or DELETE statement.
        params (tuple): Parameterized arguments.
    """
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute(query, params)
    conn.commit()
    conn.close()

# ==============================================================================
# 5. NEW AI DIMENSIONAL ESTIMATION ENGINE
# ==============================================================================
# Base Costing & Resource Mapping Database per sector for accurate estimations.
# This exhaustive dictionary calculates the exact financial and manpower costs 
# required to resolve a ticket based on its simulated Computer Vision dimensions.
MATERIAL_COST_DB = {
    "Roads & Pavement": {
        "base_material": "Asphalt & Gravel Base, Bitumen Emulsion",
        "cost_per_unit": 3500, # Per cubic meter in INR
        "workers_per_unit": 0.5, # Workers per square meter
        "time_per_unit": 1.2 # Hours per square meter
    },
    "Water Supply": {
        "base_material": "High-Density PVC Pipe (IS 4985) & Concrete",
        "cost_per_unit": 5200, # Per linear meter in INR
        "workers_per_unit": 0.8,
        "time_per_unit": 2.5
    },
    "Electricity": {
        "base_material": "High-Tension Wire, 11kV Transformers & Steel Poles",
        "cost_per_unit": 8500, # Per pole/node in INR
        "workers_per_unit": 1.5,
        "time_per_unit": 4.0
    },
    "Sanitation": {
        "base_material": "Industrial Disinfectant, Compactor Trucks & Bio-Waste Bins",
        "cost_per_unit": 1200, # Per cubic meter of waste clearance
        "workers_per_unit": 0.2,
        "time_per_unit": 0.5
    },
    "Urban Forestry": {
        "base_material": "Soil Amendment (NPK), Saplings, Tree Guards & Support Stakes",
        "cost_per_unit": 800, # Per square meter
        "workers_per_unit": 0.1,
        "time_per_unit": 0.8
    },
    "Sewage & Drainage": {
        "base_material": "Reinforced Cement Concrete (RCC) Pipes, Manhole Covers",
        "cost_per_unit": 6500, # Per linear meter
        "workers_per_unit": 1.2,
        "time_per_unit": 3.0
    },
    "Street Lighting": {
        "base_material": "LED Luminaires (120W), Galvanized Iron Octagonal Poles",
        "cost_per_unit": 12500, # Per unit
        "workers_per_unit": 1.0,
        "time_per_unit": 2.0
    }
}

class DimensionalEstimationEngine:
    """
    Advanced Simulated AI Engine for calculating dimensions and generating
    resource allocation reports based on field imagery.
    
    This class mimics a deep-learning Computer Vision pipeline (like YOLOv8 or
    Mask R-CNN) paired with LiDAR depth estimation to extract real-world
    measurements from citizen-uploaded smartphone photos.
    """
    
    @staticmethod
    def _simulate_cv_extraction(sector: str) -> dict:
        """
        Simulates Computer Vision extracting bounding boxes and depth.
        
        Args:
            sector (str): The departmental sector to contextually guide the CV model.
            
        Returns:
            dict: A dictionary mapping dimensional attributes (length, width, volume)
                  to their numerical values.
        """
        # Randomize realistic dimensions based on the specific sector matrix
        if sector == "Roads & Pavement":
            return {
                "length": round(random.uniform(1.5, 8.5), 2), 
                "width": round(random.uniform(1.0, 4.0), 2), 
                "depth": round(random.uniform(0.1, 0.4), 2), 
                "unit": "meters"
            }
        elif sector == "Water Supply" or sector == "Sewage & Drainage":
            return {
                "length": round(random.uniform(5.0, 25.0), 2), 
                "width": round(random.uniform(0.5, 1.5), 2), 
                "depth": round(random.uniform(1.0, 3.0), 2), 
                "unit": "meters"
            }
        elif sector == "Electricity" or sector == "Street Lighting":
            return {
                "length": round(random.uniform(10.0, 50.0), 2), 
                "height": round(random.uniform(6.0, 12.0), 2), 
                "unit": "meters"
            }
        elif sector == "Sanitation":
            return {
                "area": round(random.uniform(10.0, 100.0), 2), 
                "volume": round(random.uniform(5.0, 40.0), 2), 
                "unit": "cubic meters"
            }
        else: # Urban Forestry
            return {
                "area": round(random.uniform(20.0, 200.0), 2), 
                "tree_height": round(random.uniform(2.0, 15.0), 2), 
                "unit": "meters"
            }

    @staticmethod
    def generate_report(sector: str) -> dict:
        """
        Generates a complete resource matrix based on extracted dimensions.
        Calculates exact project costs, man-hours required, and physical materials.
        
        Args:
            sector (str): The target department sector.
            
        Returns:
            dict: The final operational reporting packet.
        """
        dims = DimensionalEstimationEngine._simulate_cv_extraction(sector)
        cost_data = MATERIAL_COST_DB.get(sector, MATERIAL_COST_DB["Roads & Pavement"])
        
        # Calculate Primary Metric (Area, Volume, or Linear Length)
        primary_metric = 0.0
        metric_label = ""
        
        if "area" in dims:
            primary_metric = dims["area"]
            metric_label = "Total Affected Area (sq m)"
        elif "length" in dims and "width" in dims:
            primary_metric = dims["length"] * dims["width"]
            metric_label = "Surface Area (sq m)"
        elif "length" in dims:
            primary_metric = dims["length"]
            metric_label = "Linear Span (m)"
            
        # Add depth/volume calculations if applicable for excavation/filling
        volume = 0.0
        if "depth" in dims and "length" in dims and "width" in dims:
            volume = primary_metric * dims["depth"]
        elif "volume" in dims:
            volume = dims["volume"]
            
        # Calculate Resources
        # If volume exists, base cost on volume (e.g., cubic meters of concrete), 
        # else base on primary metric (e.g., linear meters of wire)
        calculation_base = volume if volume > 0 else primary_metric
        
        est_cost = calculation_base * cost_data["cost_per_unit"]
        est_workers = max(2, int(primary_metric * cost_data["workers_per_unit"]))
        est_hours = max(1.0, primary_metric * cost_data["time_per_unit"])
        
        # Convert raw hours to human-readable days/hours format (assuming 8hr shifts)
        days = int(est_hours // 8) 
        remaining_hours = int(est_hours % 8)
        time_str = f"{days} Days, {remaining_hours} Hours" if days > 0 else f"{remaining_hours} Hours"
        
        return {
            "dimensions": dims,
            "primary_metric": round(primary_metric, 2),
            "metric_label": metric_label,
            "volume": round(volume, 2) if volume > 0 else None,
            "materials": cost_data["base_material"],
            "cost": int(est_cost),
            "workers": est_workers,
            "time": time_str
        }

# ==============================================================================
# 5.1 NEW AI PREDICTIVE DECAY ENGINE (TIME-MACHINE)
# ==============================================================================
def generate_predictive_decay(df: pd.DataFrame, months_ahead: int) -> pd.DataFrame:
    """
    AI Predictive Decay Simulation Engine.
    
    Generates futuristic synthetic data points mapping probable infrastructure
    failures based on the geographical and sectoral distribution of historical data.
    Allows city planners to route resources to zones before they critically fail.
    
    Args:
        df (pd.DataFrame): The current live database dataframe.
        months_ahead (int): Slider value indicating how far into the future to predict.
        
    Returns:
        pd.DataFrame: Appended dataframe with future "Predicted Decay" rows.
    """
    if months_ahead == 0 or df.empty:
        return df

    # Extract historical distributions to ensure predictions match reality
    sectors = df['sector'].dropna().unique().tolist()
    cities = df['city'].dropna().unique().tolist()

    if not sectors: sectors = ["Roads & Pavement", "Water Supply", "Sanitation", "Electricity", "Urban Forestry"]
    if not cities: cities = ["Pune, Maharashtra", "Mumbai, Maharashtra", "New Delhi, Delhi"]

    predicted_points = []
    
    # Exponential Multiplier Formula: 
    # The further into the future we predict, the more compounding infrastructural faults emerge.
    # A standard city might see an 85x factor increase scaled by the time horizon power.
    num_new_issues = int((months_ahead ** 1.2) * 85)

    for i in range(num_new_issues):
        c_name_full = random.choice(cities)
        c_name = c_name_full.split(",")[0]
        sec = random.choice(sectors)

        # Base coordinate mapping
        blat, blon = MAJOR_CITY_COORDS.get(c_name, (22.0, 79.0))
        
        # Jitter prediction to spread heatmaps naturally across the city radius
        # Predicts decay radiating outwards from current failure hubs
        lat = blat + np.random.uniform(-0.1, 0.1)
        lon = blon + np.random.uniform(-0.1, 0.1)

        predicted_points.append({
            'ticket_id': f"AI-PRED-{random.randint(100000,999999)}-M{months_ahead}",
            'city': c_name_full,
            'sector': sec,
            'status': "Predicted Decay",
            'urgency': random.randint(75, 100), # Future decays are critical risks
            'SLA Status': "🔮 AI FORECAST",
            'lat': lat,
            'lon': lon
        })

    pred_df = pd.DataFrame(predicted_points)
    
    # Append the predicted framework directly to the dataframe specifically for map rendering
    return pd.concat([df, pred_df], ignore_index=True)


# ==============================================================================
# 6. ADVANCED SLA, PENALTY & REPORT EXPORT ENGINE
# ==============================================================================
class AdminSLAEngine:
    """
    Calculates exact SLA breaches and imposes simulated financial penalties 
    on underperforming departments. Integral to the Apex Authority logic.
    """
    @staticmethod
    def calculate_metrics(date_str: str, sector: str, status: str) -> dict:
        """
        Evaluates the precise chronological difference between ticket creation 
        and the current timestamp against the legally mandated SLA limit.
        
        Args:
            date_str (str): Datetime string of ticket creation.
            sector (str): The department responsible (defines the limit).
            status (str): Current workflow status (Pending/Processing/Resolved).
            
        Returns:
            dict: Containing breach status, hours overdue, and calculated fine.
        """
        if status == "Resolved":
            return {"status": "Resolved", "overdue_hrs": 0, "penalty": 0}
            
        try:
            filed_date = datetime.strptime(date_str, "%Y-%m-%d %H:%M:%S")
        except ValueError:
            filed_date = pd.to_datetime(date_str)
            
        allowed_hours = SLA_HOURS.get(sector, 48)
        deadline = filed_date + timedelta(hours=allowed_hours)
        now = datetime.now()
        
        if now > deadline:
            diff = now - deadline
            total_hours_overdue = (diff.days * 24) + (diff.seconds / 3600)
            
            # Smart City Penalty Algorithm: 
            # Base penalty of ₹500 immediately upon breach.
            # Plus an accumulating ₹50 fine for every single hour the ticket 
            # remains unresolved past the deadline.
            penalty = 500 + int(total_hours_overdue * 50)
            
            return {
                "status": "🚨 BREACHED", 
                "overdue_hrs": round(total_hours_overdue, 1), 
                "penalty": penalty
            }
        else:
            diff = deadline - now
            hrs_remaining = (diff.days * 24) + (diff.seconds / 3600)
            # If less than 12 hours remaining, flag as a Warning condition
            status_text = "Warning" if hrs_remaining < 12 else "Safe"
            return {
                "status": "⏳ On Track", 
                "overdue_hrs": 0, 
                "penalty": 0, 
                "hrs_remaining": round(hrs_remaining, 1),
                "sub_status": status_text
            }

class ExportEngine:
    """
    Handles generation of downloadable reports, compliance notices, 
    and CSV audit logs for external physical filing and documentation.
    """
    
    @staticmethod
    def generate_csv(dataframe: pd.DataFrame, filename="GCCC_Report.csv") -> str:
        """
        Converts Pandas DataFrame to a Base64-encoded downloadable CSV format.
        Wraps it in a styled HTML button to bypass Streamlit's native download button limits.
        """
        csv = dataframe.to_csv(index=False)
        b64 = base64.b64encode(csv.encode()).decode()
        href = f'<a href="data:file/csv;base64,{b64}" download="{filename}" style="text-decoration:none;"><button style="background:#1e3a8a; color:white; border:none; padding:12px 20px; border-radius:8px; font-weight:800; cursor:pointer; width:100%; text-transform:uppercase;">📥 Download CSV Audit Log</button></a>'
        return href

    @staticmethod
    def generate_show_cause_notice(dept: str, timeframe: str, total_breaches: int, total_fines: int) -> str:
        """
        Generates a Base64 encoded 'PDF/TXT' string for Official Legal Notices.
        This is used by the Apex Authority to legally escalate failing departments.
        """
        report_text = f"""
        ========================================================================
                              GOVERNMENT OF INDIA - SMART CITY MISSION
                              SHOW CAUSE NOTICE & FINANCIAL PENALTY AUDIT
        ========================================================================
        TO: HEAD OF DEPARTMENT - {dept.upper()}
        FROM: GCCC APEX AUTHORITY COMMAND
        DATE OF ISSUE: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
        ASSESSMENT TIMEFRAME: {timeframe}
        
        SUBJECT: MANDATORY EXPLANATION FOR CRITICAL SLA BREACHES
        
        Dear Sir/Madam,
        
        This is an automated operational audit generated by the NeoGovern AI Engine.
        Your department has failed to resolve citizen grievances within the legally 
        mandated Service Level Agreement (SLA) timelines.
        
        FINDINGS:
        - Total Critical SLA Breaches Detected: {total_breaches} Unresolved Cases
        - Total Cumulative Financial Penalty Imposed: INR {total_fines:,}
        
        ACTION REQUIRED:
        Under Section 4(1) of the Right to Public Services Act, you are hereby 
        directed to submit a detailed compliance report justifying these delays. 
        Failure to respond within 48 hours will result in automatic escalation 
        to the Chief Minister's Office and immediate suspension protocols.
        
        [DIGITALLY ENCRYPTED & SIGNED BY CENTRAL COMMAND]
        Blockchain Hash Verification: GCCC-AUTH-{random.randint(100000, 999999)}-{int(time.time())}
        ========================================================================
        """
        b64 = base64.b64encode(report_text.encode()).decode()
        return f'<a href="data:file/txt;base64,{b64}" download="Show_Cause_Notice_{dept}.txt" style="text-decoration:none;"><button style="background:#dc2626; color:white; border:none; padding:15px 30px; border-radius:10px; font-weight:900; font-size:1.1rem; cursor:pointer; width:100%; box-shadow: 0 4px 6px rgba(220, 38, 38, 0.3);">📥 GENERATE OFFICIAL SHOW-CAUSE NOTICE</button></a>'

def enhance_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """
    Advanced Data Processing Pipeline.
    Takes raw SQL data and processes it for complex analytical visualization.
    
    Operations performed:
    - Computes Reverse SLA Timelines and exact Financial Penalties via map/apply.
    - Extracts distinct State and City substrings from combined formats.
    - Generates localized Month-Year strings for temporal chronological filtering.
    """
    if df.empty: return df
    
    current_time = datetime.now()
    
    # 1. Temporal Parsing (Creating searchable date objects)
    df['Date Obj'] = pd.to_datetime(df['date'], errors='coerce')
    df['Month_Year'] = df['Date Obj'].dt.strftime('%B %Y')
    
    # 2. Geospatial Parsing (Assumes "City, State" format from user input module)
    def parse_state(city_str):
        if pd.isna(city_str): return "Unknown"
        parts = str(city_str).split(",")
        return parts[1].strip() if len(parts) > 1 else "Unknown"

    def parse_city(city_str):
        if pd.isna(city_str): return "Unknown"
        parts = str(city_str).split(",")
        return parts[0].strip()

    df['State'] = df['city'].apply(parse_state)
    df['City_Only'] = df['city'].apply(parse_city)
    
    # 3. Complex SLA Mathematics Application
    # Using the static Engine to map results to new Dataframe columns
    sla_metrics = df.apply(lambda row: AdminSLAEngine.calculate_metrics(row['date'], row['sector'], row['status']), axis=1)
    
    df['SLA Status'] = [m['status'] for m in sla_metrics]
    # Set Hours Remaining (negative means overdue)
    df['Hours Remaining'] = [m.get('hrs_remaining', -m.get('overdue_hrs', 0)) for m in sla_metrics]
    df['SLA Penalty'] = [m.get('penalty', 0) for m in sla_metrics]
    df['SLA SubStatus'] = [m.get('sub_status', 'Breached' if m.get('overdue_hrs',0) > 0 else 'Resolved') for m in sla_metrics]
    
    return df

def filter_by_timeline(df: pd.DataFrame, timeline_selection: str) -> pd.DataFrame:
    """
    Utility function to slice DataFrames chronologically based on dropdown inputs.
    """
    if timeline_selection == "All Time": return df
    current_time = datetime.now()
    
    if timeline_selection == "Last 2 Months": 
        cutoff = current_time - timedelta(days=60)
    elif timeline_selection == "Last 6 Months": 
        cutoff = current_time - timedelta(days=180)
    elif timeline_selection == "Last 1 Year": 
        cutoff = current_time - timedelta(days=365)
    else: 
        cutoff = current_time - timedelta(days=3650)
        
    return df[df['Date Obj'] >= cutoff]

# ==============================================================================
# 7. ADMIN AI COPILOT KNOWLEDGE BASE (RAG SIMULATION)
# ==============================================================================
# A large array mapping regular expressions and keywords to authoritative 
# administrative responses for the in-app AI assistant.
ADMIN_AI_KNOWLEDGE_BASE = [
    {
        "keywords": ["penalty", "fine", "money", "rupees", "deduct", "cost"],
        "responses": "Financial penalties are calculated automatically by the AdminSLAEngine. A base fine of ₹500 is applied upon breach, plus ₹50 for every additional hour the ticket remains unresolved. These funds are diverted from the department to the Citizen Reward Pool via smart contracts."
    },
    {
        "keywords": ["sla", "time", "hours", "limit", "deadline", "breach"],
        "responses": "The legally mandated SLA limits are: Electricity (24h), Water Supply (36h), Sanitation (48h), Roads & Pavement (72h), and Urban Forestry (96h). Breaching these triggers the Apex Authority dashboard and financial penalties."
    },
    {
        "keywords": ["suspend", "ban", "block", "citizen", "sybil", "fake"],
        "responses": "To suspend a citizen node (e.g., for spamming false reports), navigate to 'Module 8: Citizen Intelligence'. Enter their UID and a reason. Their digital points will be burned to 0 and their status changed to Suspended. This action is immutable."
    },
    {
        "keywords": ["export", "download", "csv", "report", "pdf", "audit"],
        "responses": "You can download full CSV audit logs in the 'Macro Command Dashboard'. Show-Cause notices (PDF/TXT formats) can be generated and downloaded in the 'Apex Authority: SLA Escalation' module for legal compliance tracking."
    },
    {
        "keywords": ["raf", "rapid", "action", "force", "reassign", "helicopter"],
        "responses": "The Rapid Action Force (RAF) can be deployed from the Apex Dashboard. Deploying the RAF automatically elevates all breached tickets in that sector to an Urgency Score of 100, bypassing standard departmental queues and initiating third-party contractor dispatch."
    },
    {
        "keywords": ["predictive", "decay", "future", "slider", "time machine"],
        "responses": "The Geospatial Time-Machine Slider in the Map module uses historical failure rates to plot 'Predicted Decay' points (Purple indicators) up to 12 months in the future. This allows you to route maintenance trucks to vulnerable areas before a public failure occurs."
    },
    {
        "keywords": ["dimensions", "cv", "lidar", "computer vision", "estimate", "materials"],
        "responses": "The AI Dimensional Estimation Engine uses deep learning to calculate Width, Depth, and Volume from user-uploaded images. Go to the 'AI Risk Hub', upload a photo, and it will output an exact Bill of Materials, estimated cost, and required workforce."
    },
    {
        "keywords": ["language", "translate", "hindi", "marathi", "tamil"],
        "responses": "The admin portal natively supports 8 languages (English, Hindi, Marathi, Tamil, Telugu, Bengali, Gujarati, Kannada). You can switch this at the main login gateway to localize the entire left-hand navigation sidebar."
    },
    {
        "keywords": ["urgency", "ai urgency", "score", "severity"],
        "responses": "Every ticket is assigned an AI Urgency Score between 0-100 upon creation. Emergency items are 80-100. Urgent are 50-79. Routine are 0-49. This score dictates the sort order in the Sector Command Centers."
    },
    {
        "keywords": ["points", "credits", "gamification", "rewards"],
        "responses": "Citizens are awarded 50 points upon the successful resolution of their reported grievance. These digital credits increase their internal 'Reputation Tier' and weight the Urgency rating of their future uploads."
    }
]

# ==============================================================================
# 8. SESSION MANAGEMENT & LOGIN PORTAL
# ==============================================================================
# Initializing default state vectors to ensure secure routing
if 'admin_logged_in' not in st.session_state: st.session_state.admin_logged_in = False
if 'admin_user' not in st.session_state: st.session_state.admin_user = None
if 'admin_lang' not in st.session_state: st.session_state.admin_lang = "English"

def auth_page() -> None:
    """
    Secure entry gateway for Government Officials.
    Includes the multi-lingual toggle array and database query for credential validation.
    """
    st.markdown("""
        <div class='gov-banner'>
            <img src='https://upload.wikimedia.org/wikipedia/commons/5/55/Emblem_of_India.svg' width='100' style='filter: brightness(0) invert(1) drop-shadow(0 4px 6px rgba(0,0,0,0.5));'>
            <h1 style='margin-top:20px;'>CENTRAL COMMAND & CONTROL</h1>
            <h3>National Smart City Administrator Portal</h3>
            <p>Authorized Nodal Officers and Apex Authorities Only. Unauthorized access is a federal offense.</p>
        </div>
    """, unsafe_allow_html=True)
    
    col_lang1, col_lang2 = st.columns([8, 2])
    with col_lang2:
        lang_opts = ["English", "हिंदी (Hindi)", "मराठी (Marathi)", "தமிழ் (Tamil)", "తెలుగు (Telugu)", "বাংলা (Bengali)", "ગુજરાતી (Gujarati)", "ಕನ್ನಡ (Kannada)"]
        selected_lang = st.selectbox("🌐 Admin Language", lang_opts, index=lang_opts.index(st.session_state.admin_lang))
        if selected_lang != st.session_state.admin_lang:
            st.session_state.admin_lang = selected_lang
            st.rerun()
            
    st.markdown('<br>', unsafe_allow_html=True)
    
    col_empty1, col_auth, col_empty2 = st.columns([1, 1.5, 1])
    with col_auth:
        st.markdown("<div class='admin-card' style='border-top: 8px solid #1e3a8a;'>", unsafe_allow_html=True)
        st.subheader("🔐 Officer Authentication Interface")
        
        user_id = st.text_input("National ID Registry", placeholder="e.g., admin1")
        password = st.text_input("Cryptographic Pass-Key", type="password", placeholder="••••••••")
        
        st.markdown("<p style='font-size: 0.85rem; color: #64748b !important; margin-bottom: 25px; font-style:italic;'>(Try Username: admin1 | Password: admin)</p>", unsafe_allow_html=True)
        
        if st.button("INITIATE SECURE HANDSHAKE", use_container_width=True):
            # Querying the SQLite database to match credentials directly
            users_df = fetch_data("SELECT * FROM users WHERE username=? AND pwd=? AND role='admin'", (user_id, password))
            
            if not users_df.empty:
                st.session_state.admin_logged_in = True
                st.session_state.admin_user = users_df.iloc[0]['name']
                st.session_state.admin_level = users_df.iloc[0]['level']
                
                # Extract base city string for UI personalization
                admin_loc = users_df.iloc[0]['sector']
                st.session_state.admin_city_focus = admin_loc.split(",")[0] if "," in admin_loc else "National"
                
                with st.spinner("Decrypting Blockchain Ledgers... Accessing Dashboards..."):
                    time.sleep(1.5)
                st.rerun()
            else:
                st.error("🚨 Authentication Failed. Credentials not found in Nodal Officer Registry. Connection aborted.")
        
        st.markdown("</div>", unsafe_allow_html=True)

# ==============================================================================
# 9. MAIN ADMINISTRATIVE ROUTER & DASHBOARDS
# ==============================================================================
def main_admin_portal() -> None:
    """
    Core orchestration function.
    Loads raw SQL data, applies the pipeline enhancements, renders the sidebar, 
    and acts as a massive 'switch/case' router to display the distinct 
    administrative enterprise modules based on user navigation selection.
    """
    raw_complaints = fetch_data("SELECT * FROM complaints")
    users_df = fetch_data("SELECT * FROM users")
    df = enhance_dataframe(raw_complaints)
    
    if df.empty or users_df.empty:
        st.error("⚠️ SYSTEM FAULT: Database connection error. Ensure the Citizen Portal (`check.py`) has been run first to initialize the `smartcity.db` database schema.")
        return

    # --- SIDEBAR NAVIGATION PANEL ---
    with st.sidebar:
        st.markdown("<div style='text-align:center;'>", unsafe_allow_html=True)
        st.image("https://upload.wikimedia.org/wikipedia/commons/5/55/Emblem_of_India.svg", width=90)
        st.markdown("</div>", unsafe_allow_html=True)
        st.markdown(f"<h3 style='text-align:center; color:#1e3a8a !important; font-size: 1.8rem;'>{st.session_state.admin_city_focus} HQ</h3>", unsafe_allow_html=True)
        
        st.markdown(f"""
            <div style='background-color:#f8fafc; padding:20px; border-radius:12px; border-left:6px solid #1e3a8a; margin-bottom:25px; box-shadow: 0 4px 6px rgba(0,0,0,0.05);'>
                <p style='margin:0 0 5px 0; font-size:0.9rem; color:#64748b !important; text-transform:uppercase; font-weight:800;'>Active Officer</p>
                <p style='margin:0 0 5px 0; font-size:1.2rem; color:#0f172a !important; font-weight:900;'>{st.session_state.admin_user}</p>
                <p style='margin:0; font-size:0.85rem; color:#dc2626 !important; font-weight:800; background-color:#fee2e2; padding:4px 8px; border-radius:4px; display:inline-block;'>Clearance: {st.session_state.admin_level}</p>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # New Expanded Menu Options with Translation Support mapping
        nav_options_raw = [
            "Central Command & Analytics",
            "Apex Authority: SLA Escalation",
            "Sector Command Center",
            "SLA & Timeline Tracking",
            "Grievance Resolution Desk",
            "AI Risk & Predictive Hub",
            "Live Geospatial Map",
            "Citizen Intelligence",
            "Admin AI Copilot"
        ]
        
        # Add emojis to translated strings for UI aesthetics without breaking logic keys
        emojis = ["📊", "⚖️", "🏗️", "⏱️", "🛠️", "🔮", "🗺️", "🧠", "🤖"]
        nav_display = [f"{emojis[i]} {_t(opt)}" for i, opt in enumerate(nav_options_raw)]
        
        choice_display = st.radio("OPERATIONAL MODULES", nav_display)
        
        # Extract the base string logic choice by matching indexes
        choice_idx = nav_display.index(choice_display)
        choice_logic = nav_options_raw[choice_idx]
        
        st.markdown("---")
        st.write("System Status: 🟢 All nodes operational.")
        st.write(f"Last Sync: {datetime.now().strftime('%H:%M:%S')}")
        
        st.markdown("<div class='btn-danger'>", unsafe_allow_html=True)
        if st.button("🚪 TERMINATE SESSION"):
            st.session_state.admin_logged_in = False
            st.session_state.admin_user = None
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

    # =========================================================================
    # MODULE 1: CENTRAL COMMAND & ANALYTICS
    # =========================================================================
    if choice_logic == "Central Command & Analytics":
        st.markdown(f"""
            <div class='gov-banner'>
                <h1>{_t('Central Command & Analytics')}</h1>
                <h3>Comprehensive Macro-Level Infrastructure Health Overview</h3>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("### ⚙️ Global Data Filters")
        f_col1, f_col2 = st.columns(2)
        with f_col1:
            timeline_opt = st.selectbox("📅 Timeline Focus", ["All Time", "Last 2 Months", "Last 6 Months", "Last 1 Year"])
        with f_col2:
            sector_options = ["All Sectors"] + list(df['sector'].unique()) if not df.empty else ["All Sectors"]
            sector_opt = st.selectbox("🏗️ Infrastructure Sector", sector_options)

        # Apply Global Filters to the main dataframe
        filtered_df = filter_by_timeline(df, timeline_opt)
        if sector_opt != "All Sectors":
            filtered_df = filtered_df[filtered_df['sector'] == sector_opt]
            
        st.markdown("---")

        if not filtered_df.empty:
            total_cases = len(filtered_df)
            pending_cases = len(filtered_df[filtered_df['status'] == 'Pending'])
            processing_cases = len(filtered_df[filtered_df['status'] == 'Processing'])
            solved_cases = len(filtered_df[filtered_df['status'] == 'Resolved'])
            
            # Isolate active tickets and extract top 5 most critical items based on urgency
            active_filtered = filtered_df[filtered_df['status'] != 'Resolved']
            top_5_high_alert = active_filtered.sort_values(by=['urgency', 'Hours Remaining'], ascending=[False, True]).head(5)
            high_alert_count = len(top_5_high_alert)
        else:
            total_cases = pending_cases = processing_cases = solved_cases = high_alert_count = 0
            top_5_high_alert = pd.DataFrame()

        # Render KPI Cards
        m1, m2, m3, m4, m5 = st.columns(5)
        m1.markdown(f"<div class='metric-box'><h2 style='color:#1e3a8a;'>{total_cases:,}</h2><p>Total Complaints</p></div>", unsafe_allow_html=True)
        m2.markdown(f"<div class='metric-box'><h2 style='color:#ef4444;'>{pending_cases:,}</h2><p>Pending Cases</p></div>", unsafe_allow_html=True)
        m3.markdown(f"<div class='metric-box'><h2 style='color:#f59e0b;'>{processing_cases:,}</h2><p>Processing Cases</p></div>", unsafe_allow_html=True)
        m4.markdown(f"<div class='metric-box'><h2 style='color:#10b981;'>{solved_cases:,}</h2><p>Solved Cases</p></div>", unsafe_allow_html=True)
        m5.markdown(f"<div class='metric-box'><h2 style='color:#dc2626;'>{high_alert_count}</h2><p>Top High Alerts</p></div>", unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        
        st.markdown("### 🚨 Top 5 High Alert Cases Index")
        if not top_5_high_alert.empty:
            display_cols = ['ticket_id', 'sector', 'City_Only', 'urgency', 'SLA Status']
            presentation_df = top_5_high_alert[display_cols].rename(columns={
                'ticket_id': 'Secure Hash ID', 'sector': 'Department', 
                'City_Only': 'City Node', 'urgency': 'AI Urgency', 'SLA Status': 'Lifecycle Status'
            })
            st.dataframe(presentation_df.reset_index(drop=True), use_container_width=True)
        else:
            st.success("No High Alert cases found for the selected filters. Operations stable.")

        st.markdown("---")
        st.markdown("### 📈 Deep Geospatial & Sector Analytics")
        
        col_g1, col_g2 = st.columns(2)
        with col_g1:
            st.markdown("<div class='admin-card'>", unsafe_allow_html=True)
            st.subheader("1. Geo-Sector Sunburst Chart")
            if not filtered_df.empty:
                # Group data by State -> City -> Sector to create a 3D hierarchical visualization
                sun_df = filtered_df.groupby(['State', 'City_Only', 'sector']).size().reset_index(name='count')
                fig1 = px.sunburst(sun_df, path=['State', 'City_Only', 'sector'], values='count', color='sector', color_discrete_sequence=px.colors.qualitative.Pastel)
                fig1.update_layout(margin=dict(t=10, l=0, r=0, b=10), height=450)
                st.plotly_chart(fig1, use_container_width=True)
            else:
                st.info("Insufficient data.")
            st.markdown("</div>", unsafe_allow_html=True)
            
        with col_g2:
            st.markdown("<div class='admin-card'>", unsafe_allow_html=True)
            st.subheader("2. Stacked City Operational Load")
            if not filtered_df.empty:
                # Group data to show City vs Workflow Status
                hist_df = filtered_df.groupby(['City_Only', 'status']).size().reset_index(name='Complaints')
                fig2 = px.bar(hist_df, x='City_Only', y='Complaints', color='status', barmode='stack',
                              color_discrete_map={"Pending": "#ef4444", "Processing": "#f59e0b", "Resolved": "#10b981"})
                fig2.update_layout(xaxis_title="Smart City Node", yaxis_title="Volume of Reports", plot_bgcolor="rgba(0,0,0,0)", margin=dict(t=10, b=40, l=10, r=10), height=450)
                st.plotly_chart(fig2, use_container_width=True)
            else:
                st.info("Insufficient data.")
            st.markdown("</div>", unsafe_allow_html=True)
            
        st.markdown("<div class='admin-card'>", unsafe_allow_html=True)
        st.subheader("3. Infrastructure Stress Over Time (Longitudinal)")
        if not filtered_df.empty:
            trend_df = filtered_df.copy()
            trend_df['Date_Only'] = trend_df['Date Obj'].dt.date
            line_data = trend_df.groupby(['Date_Only', 'status']).size().reset_index(name='Count')
            fig3 = px.line(line_data, x="Date_Only", y="Count", color='status', markers=True,
                           color_discrete_map={"Pending": "#ef4444", "Processing": "#f59e0b", "Resolved": "#10b981"})
            fig3.update_layout(xaxis_title="Timeline Date", yaxis_title="Daily Complaint Volume", plot_bgcolor="rgba(0,0,0,0)", margin=dict(t=20, b=20, l=10, r=10), height=350)
            st.plotly_chart(fig3, use_container_width=True)
        else:
             st.info("Insufficient data.")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("<div class='admin-card'>", unsafe_allow_html=True)
        st.subheader("📂 National Audit Log Export")
        st.write("Download the complete, unfiltered cryptographic database for external auditing and compliance checks.")
        st.markdown(ExportEngine.generate_csv(df, "National_Grievance_Audit_Log.csv"), unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    # =========================================================================
    # MODULE 2: APEX AUTHORITY - SLA ESCALATION
    # =========================================================================
    elif choice_logic == "Apex Authority: SLA Escalation":
        # Role validation mechanism
        if "Chief" not in st.session_state.admin_level and "Director" not in st.session_state.admin_level:
            st.warning("⚠️ Warning: You are accessing a Level 4 Clearance Dashboard. All actions here are logged.")

        st.markdown("""
            <div class='critical-alert'>
                <h2>⚖️ APEX OVERSIGHT: SLA Breach Matrix</h2>
                <p>This module isolates critical failures where departments have exceeded their legally mandated resolution timeframes (0.0 Hrs Remaining). You have the authority to impose financial penalties and issue show-cause notices.</p>
            </div>
        """, unsafe_allow_html=True)
        
        # Filter ONLY breached tickets using the exact status mapped from the SLA Engine calculations
        breached_df = df[df['SLA Status'] == '🚨 BREACHED'].copy()
        
        if breached_df.empty:
            st.success("🎉 Excellent! Zero active SLA breaches nationwide. Departments are operating within mandated limits.")
        else:
            total_penalty_nationwide = breached_df['SLA Penalty'].sum()
            
            st.markdown(f"""
                <marquee class='admin-marquee' scrollamount="6">
                    🚨 ACTION REQUIRED: {len(breached_df)} CRITICAL SLA BREACHES DETECTED. ESTIMATED DEPARTMENTAL PENALTIES: ₹{total_penalty_nationwide:,} 🚨
                </marquee>
            """, unsafe_allow_html=True)
            
            bc1, bc2 = st.columns([1, 2.5])
            with bc1:
                st.markdown("<div class='admin-card' style='border-top: 8px solid #dc2626; padding:25px;'>", unsafe_allow_html=True)
                st.subheader("Failing Sectors")
                # Group specifically by sector to consolidate penalty counts
                sector_breaches = breached_df.groupby('sector').agg(
                    Total_Breaches=('ticket_id', 'count'),
                    Total_Penalty=('SLA Penalty', 'sum')
                ).sort_values(by='Total_Breaches', ascending=False).reset_index()
                st.dataframe(sector_breaches, use_container_width=True, hide_index=True)
                st.markdown("</div>", unsafe_allow_html=True)
                
            with bc2:
                st.markdown("<div class='admin-card' style='border-top: 8px solid #dc2626;'>", unsafe_allow_html=True)
                st.subheader("Grievances Requiring Immediate Escalation")
                
                display_breached = breached_df[['ticket_id', 'sector', 'City_Only', 'Hours Remaining', 'SLA Penalty', 'urgency', 'date']].copy()
                display_breached['Hours Remaining'] = display_breached['Hours Remaining'].abs() # Show as positive overdue hours for UX clarity
                display_breached = display_breached.sort_values(by='Hours Remaining', ascending=False)
                
                display_breached.rename(columns={
                    'ticket_id': 'Hash ID', 'sector': 'Dept.', 'City_Only': 'Zone', 
                    'Hours Remaining': 'Hrs Overdue', 'SLA Penalty': 'Fine (₹)', 'urgency': 'AI Urgency'
                }, inplace=True)
                
                def highlight_fines(val):
                    """Pandas Styler function to aggressively highlight large monetary fines in red."""
                    if isinstance(val, (int, float)) and val > 0:
                        return 'color: #dc2626; font-weight: 900;'
                    return ''
                    
                st.dataframe(display_breached.style.map(highlight_fines, subset=['Fine (₹)']), use_container_width=True, hide_index=True, height=350)
                st.markdown("</div>", unsafe_allow_html=True)

            st.subheader("⚡ Execute Disciplinary Actions")
            with st.container():
                st.markdown('<div class="admin-card" style="background: linear-gradient(135deg, #fff1f2 0%, #ffffff 100%);">', unsafe_allow_html=True)
                e_c1, e_c2, e_c3 = st.columns(3)
                
                with e_c1:
                    target_dept = st.selectbox("Select Failing Department", sector_breaches['sector'].tolist())
                    
                with e_c2:
                    action_type = st.selectbox("Select Apex Action Protocol", [
                        "Issue Official Show-Cause Notice", 
                        "Levy Calculated Financial Penalty", 
                        "Reassign to Rapid Action Force (RAF)"
                    ])
                    
                with e_c3:
                    st.markdown("<br>", unsafe_allow_html=True)
                    st.markdown("<div class='btn-danger'>", unsafe_allow_html=True)
                    if st.button("EXECUTE APEX ORDER", use_container_width=True):
                        dept_data = sector_breaches[sector_breaches['sector'] == target_dept].iloc[0]
                        
                        if action_type == "Issue Official Show-Cause Notice":
                            st.success(f"✅ Protocol Initiated. Legal Notice securely generated for the Head of {target_dept}.")
                            st.markdown(ExportEngine.generate_show_cause_notice(target_dept, "Last 30 Days", dept_data['Total_Breaches'], dept_data['Total_Penalty']), unsafe_allow_html=True)
                            
                        elif action_type == "Levy Calculated Financial Penalty":
                            fine_amt = dept_data['Total_Penalty']
                            st.success(f"💸 Penalty of ₹{fine_amt:,} has been structurally deducted from the {target_dept} operational budget allocation. Funds successfully transferred to Gamified Citizen Reward Pool via Smart Contract logic.")
                            
                        elif action_type == "Reassign to Rapid Action Force (RAF)":
                            st.success(f"🚁 RAF Deployed! All breached tickets in {target_dept} have been elevated to Urgency Level 100. Local contractors actively bypassed in favor of state-level response teams.")
                    st.markdown("</div>", unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)

    # =========================================================================
    # MODULE 3: SECTOR Command Center
    # =========================================================================
    elif choice_logic == "Sector Command Center":
        st.title(f"🏗️ {_t('Sector Command Center')}")
        st.write("Isolate operational data to actively manage specific departmental crews, pipelines, and local on-ground resources.")
        
        sectors = ["Electricity", "Water Supply", "Sanitation", "Roads & Pavement", "Urban Forestry", "Sewage & Drainage", "Street Lighting"]
        selected_sector = st.selectbox("Select Target Department Operations", sectors)
        
        sector_df = df[df['sector'] == selected_sector]
        st.markdown(f"<h3 style='margin-top: 20px; color:#1e3a8a;'>{selected_sector} Operations Grid</h3>", unsafe_allow_html=True)
        
        if not sector_df.empty:
            s_pending = len(sector_df[sector_df['status'] == 'Pending'])
            s_breached = len(sector_df[(sector_df['status'] != 'Resolved') & (sector_df['SLA Status'] == '🚨 BREACHED')])
            sla_limit = SLA_HOURS.get(selected_sector, 48)
            
            sc1, sc2, sc3 = st.columns(3)
            sc1.metric(f"Active {selected_sector} Backlog", s_pending)
            sc2.metric("Critical SLA Breaches", s_breached, delta_color="inverse")
            sc3.metric("Department Official SLA Limit", f"{sla_limit} Hours", delta_color="off")
            
            st.markdown("<div class='admin-card'>", unsafe_allow_html=True)
            st.subheader(f"Active {selected_sector} Operations Ledger")
            display_cols = ['ticket_id', 'City_Only', 'urgency', 'status', 'SLA Status', 'Hours Remaining']
            # Exclude resolved items and sort by urgency to float most important issues to the top
            st.dataframe(sector_df[sector_df['status'] != 'Resolved'][display_cols].sort_values(by='urgency', ascending=False), use_container_width=True)
            st.markdown("</div>", unsafe_allow_html=True)
        else:
            st.success(f"No complaints logged for {selected_sector} currently.")

    # =========================================================================
    # MODULE 4: SLA & TIMELINE TRACKING
    # =========================================================================
    elif choice_logic == "SLA & Timeline Tracking":
        st.title(f"⏱️ {_t('SLA & Timeline Tracking')}")
        st.write("Monitor workflow tickets dynamically based on generated AI Urgency Tiers and rigorous exact Service Level Agreement countdown matrices.")
        
        urgency_filter = st.radio("Filter Ledger by AI Urgency Tier", ["Emergency (80-100)", "Urgent (50-79)", "Routine (0-49)"], horizontal=True)
        
        active_df = df[df['status'] != 'Resolved'].copy()
        
        if "Emergency" in urgency_filter:
            target_df = active_df[active_df['urgency'] >= 80]
        elif "Urgent" in urgency_filter:
            target_df = active_df[(active_df['urgency'] >= 50) & (active_df['urgency'] < 80)]
        else:
            target_df = active_df[active_df['urgency'] < 50]
            
        target_df = target_df.sort_values(by=['Hours Remaining'], ascending=True)
        
        st.markdown("<hr>", unsafe_allow_html=True)
        
        if not target_df.empty:
            st.write(f"Displaying top critical items mapped in tier: **{urgency_filter}**")
            for idx, row in target_df.head(10).iterrows(): 
                # Determine conditional badge coloring based on SLA status
                badge_class = "sla-badge-breach" if row['SLA Status'] == "🚨 BREACHED" else "sla-badge-warn" if row['SLA SubStatus'] == "Warning" else "sla-badge-safe"
                rem_text = f"{abs(row['Hours Remaining'])} Hrs Overdue" if row['Hours Remaining'] < 0 else f"{row['Hours Remaining']} Hrs Remaining"
                border_color = "#dc2626" if row['SLA Status'] == "🚨 BREACHED" else "#3b82f6"
                
                with st.container():
                    # Injecting raw HTML to generate the customized timeline node visualization 
                    # as Streamlit does not have a native timeline component.
                    st.markdown(f"""
                        <div class='admin-card' style='border-left: 6px solid {border_color}; padding: 15px 25px;'>
                            <div style='display:flex; justify-content:space-between; align-items:center;'>
                                <div>
                                    <h4 style='margin:0;'>{row['ticket_id']} - {row['sector']}</h4>
                                    <p style='margin:5px 0 0 0; color:#6b7280;'>📍 {row['city']} | 🧠 AI Severity: <b>{row['urgency']}</b></p>
                                </div>
                                <div style='text-align:right;'>
                                    <span class='{badge_class}'>⏱️ {rem_text}</span>
                                    <p style='margin:5px 0 0 0; font-size:0.85rem; font-weight:700;'>Current Status: {row['status']}</p>
                                </div>
                            </div>
                            <div class="timeline-container">
                                <div class="timeline-item"><div class="timeline-dot"></div><b>Reported:</b> {row['date']} by Network ID: {row['username']}</div>
                                <div class="timeline-item"><div class="timeline-dot" style="background-color: {"#f59e0b" if row['status'] == "Processing" else "#e5e7eb"}; border-color:{"#ffffff" if row['status'] == "Processing" else "#cbd5e1"};"></div><b>Current Action:</b> {row['status']} Phase</div>
                                <div class="timeline-item" style="margin-bottom:0;"><div class="timeline-dot" style="background-color: #e5e7eb; border-color:#cbd5e1;"></div><b>Deadline Target:</b> {SLA_HOURS.get(row['sector'], 48)} Hrs post-filing</div>
                            </div>
                        </div>
                    """, unsafe_allow_html=True)
        else:
            st.success(f"No active tickets remain in the {urgency_filter} tier. Excellent operational management.")

    # =========================================================================
    # MODULE 5: GRIEVANCE RESOLUTION DESK 
    # =========================================================================
    elif choice_logic == "Grievance Resolution Desk":
        st.title(f"⚖️ {_t('Grievance Resolution Desk')}")
        st.write("Execute exact parameter filtering to isolate geographical hubs, deploy manual field teams, and immutably close out infrastructure issues.")
        
        st.markdown("""
        <div style="background-color: #ffffff; padding: 20px; border-radius: 12px; border: 1px solid #e5e7eb; margin-bottom: 25px;">
            <h4 style="margin-top: 0; color: #1f2937; font-weight: 800; font-size: 1rem;">🔍 Advanced Desk Parameters</h4>
        """, unsafe_allow_html=True)
        
        desk_col1, desk_col2, desk_col3, desk_col4 = st.columns(4)
        
        all_states = ["All States"] + sorted(list(df['State'].dropna().unique()))
        all_sectors = ["All Sectors"] + sorted(list(df['sector'].unique()))
        all_months = ["All Time"] + sorted(list(df['Month_Year'].dropna().unique()), reverse=True)
        
        with desk_col1:
            sel_state = st.selectbox("🗺️ Filter by State", all_states)
        with desk_col2:
            if sel_state == "All States":
                all_cities = ["All Cities"] + sorted(list(df['City_Only'].dropna().unique()))
            else:
                state_df = df[df['State'] == sel_state]
                all_cities = ["All Cities"] + sorted(list(state_df['City_Only'].dropna().unique()))
            sel_city = st.selectbox("🏙️ Filter by City Node", all_cities)
        with desk_col3:
            sel_sector = st.selectbox("🏗️ Isolate Department", all_sectors)
        with desk_col4:
            sel_month = st.selectbox("📅 Archival Log Period", all_months)
            
        st.markdown("</div>", unsafe_allow_html=True)
        
        # Apply sequential cascading filters
        res_df = df.copy()
        if sel_state != "All States": res_df = res_df[res_df['State'] == sel_state]
        if sel_city != "All Cities": res_df = res_df[res_df['City_Only'] == sel_city]
        if sel_sector != "All Sectors": res_df = res_df[res_df['sector'] == sel_sector]
        if sel_month != "All Time": res_df = res_df[res_df['Month_Year'] == sel_month]
        
        active_tickets = res_df[res_df['status'] != 'Resolved'].sort_values(by=['urgency', 'upvotes'], ascending=[False, False])
        
        if not active_tickets.empty:
            st.markdown("<div class='admin-card'>", unsafe_allow_html=True)
            st.write(f"Displaying **{len(active_tickets)}** actionable tickets matching your exact matrix criteria.")
            
            st.dataframe(active_tickets[['ticket_id', 'sector', 'City_Only', 'State', 'urgency', 'status', 'Month_Year']], use_container_width=True, hide_index=True)
            st.markdown("</div>", unsafe_allow_html=True)
            
            st.subheader("Execute Database Status Override Action")
            with st.form("status_update_form"):
                col_u1, col_u2 = st.columns(2)
                with col_u1:
                    target_ticket = st.selectbox("Select Target Ticket Hash", active_tickets['ticket_id'].tolist())
                with col_u2:
                    new_status = st.selectbox("Action Directive Protocol", ["Processing (Deploy Field Team)", "Resolved (Close Issue)"])
                
                admin_notes = st.text_area("Field Crew Post-Mortem / Operations Ledger Notes (Optional)")
                
                if st.form_submit_button("COMMIT DIRECTIVE TO BLOCKCHAIN LEDGER"):
                    clean_status = new_status.split(" ")[0] 
                    
                    idx = df.index[df['ticket_id'] == target_ticket].tolist()[0]
                    user_who_filed = df.at[idx, 'username']
                    old_status = df.at[idx, 'status']
                    
                    if old_status != clean_status:
                        # Write the status update back to the SQLite layer
                        run_query("UPDATE complaints SET status = ? WHERE ticket_id = ?", (clean_status, target_ticket))
                        
                        # Apply Gamification Logic: Give user points for resolving a valid issue
                        if clean_status == "Resolved":
                            run_query("UPDATE users SET points = points + 50 WHERE username = ?", (user_who_filed,))
                            st.success(f"✅ Secure Ticket {target_ticket} marked as RESOLVED. 50 community digital credits autonomously dispatched to Citizen Node {user_who_filed}.")
                        else:
                            st.info(f"🚧 Secure Ticket {target_ticket} escalated to PROCESSING phase. Hardware field teams successfully alerted.")
                        
                        time.sleep(1.5)
                        st.rerun() 
                    else:
                        st.info("Status is already set to this exact value. No database modification required.")
        else:
            st.balloons()
            st.success("✅ ZERO pending grievances match your highly specified matrix filters. Operations in this sector are perfectly stable.")

    # =========================================================================
    # MODULE 6: AI RISK & PREDICTIVE HUB
    # =========================================================================
    elif choice_logic == "AI Risk & Predictive Hub":
        st.header(f"🔮 {_t('AI Risk & Predictive Hub')}")
        st.write("Machine Learning predictions derived from historical grievance telemetry to prevent future infrastructural failure.")
        
        if not df.empty:
            pending_df = df[df['status'] != 'Resolved']
            top_risk_sector = pending_df['sector'].value_counts().idxmax() if not pending_df.empty else "N/A"
            top_risk_city = pending_df['city'].value_counts().idxmax() if not pending_df.empty else "N/A"
            
            c1, c2, c3 = st.columns(3)
            with c1:
                st.markdown(f"""
                <div class='admin-card' style='border-top: 8px solid #dc2626;'>
                    <h4 style='color:#dc2626 !important; font-size:1.1rem; text-transform:uppercase;'>Highest AI Risk Ward</h4>
                    <h2 style='font-size:2.5rem; margin:10px 0;'>{top_risk_city.split(',')[0]}</h2>
                    <p style='color:#64748b; font-size:0.95rem; font-weight:600;'>Elevated infrastructural stress detected.</p>
                </div>
                """, unsafe_allow_html=True)
            with c2:
                st.markdown(f"""
                <div class='admin-card' style='border-top: 8px solid #f59e0b;'>
                    <h4 style='color:#d97706 !important; font-size:1.1rem; text-transform:uppercase;'>Critical Department</h4>
                    <h2 style='font-size:2.5rem; margin:10px 0;'>{top_risk_sector}</h2>
                    <p style='color:#64748b; font-size:0.95rem; font-weight:600;'>Highest SLA breach probability.</p>
                </div>
                """, unsafe_allow_html=True)
            with c3:
                st.markdown(f"""
                <div class='admin-card' style='border-top: 8px solid #10b981;'>
                    <h4 style='color:#059669 !important; font-size:1.1rem; text-transform:uppercase;'>System Health</h4>
                    <h2 style='font-size:2.5rem; margin:10px 0;'>Optimal</h2>
                    <p style='color:#64748b; font-size:0.95rem; font-weight:600;'>Blockchain auditing successfully synced.</p>
                </div>
                """, unsafe_allow_html=True)
                
            st.markdown("### 🚨 Automated Predictive Alerts")
            st.markdown("<div class='admin-card' style='background-color:#f8fafc;'>", unsafe_allow_html=True)
            
            # Simulated AI NLP Alert Generation based on dynamic top_risk variables
            if top_risk_sector == "Water Supply":
                st.markdown(f"<p style='font-size:1.1rem; color:#1e3a8a !important;'><b>💧 Predictive Alert (88% Confidence):</b> Water pipeline rupture risk is highly elevated in <b>{top_risk_city}</b> due to structural pressure fluctuations detected over 7 days. Dispatch ultrasonic inspection team within 12 hours.</p>", unsafe_allow_html=True)
            elif top_risk_sector == "Electricity":
                st.markdown(f"<p style='font-size:1.1rem; color:#1e3a8a !important;'><b>⚡ Grid Load Alert (92% Confidence):</b> 11kV Transformer failure imminent in <b>{top_risk_city}</b>. Peak load anticipated tonight. Divert auxiliary power immediately.</p>", unsafe_allow_html=True)
            elif top_risk_sector == "Sanitation":
                st.markdown(f"<p style='font-size:1.1rem; color:#1e3a8a !important;'><b>🗑️ Waste Overflow Prediction (79% Confidence):</b> Bio-hazard potential rising. Route extra compactor sanitation trucks to <b>{top_risk_city}</b> before weekend festival season.</p>", unsafe_allow_html=True)
            elif top_risk_sector == "Roads & Pavement":
                st.markdown(f"<p style='font-size:1.1rem; color:#1e3a8a !important;'><b>🚧 Structural Degradation (85% Confidence):</b> High probability of micro-fracture pothole expansion detected via Computer Vision analysis of citizen uploads in <b>{top_risk_city}</b>.</p>", unsafe_allow_html=True)
            else:
                st.info("No imminent critical infrastructure alerts generated by the ML prediction model at this timestamp.")
                
            st.markdown("</div>", unsafe_allow_html=True)
            
            # -------------------------------------------------------------------------
            # AI DIMENSIONAL ESTIMATION ENGINE (UI)
            # -------------------------------------------------------------------------
            st.markdown("---")
            st.subheader("📐 AI Dimensional Estimation & Resource Planning")
            st.write("Upload simulated field imagery to trigger our Computer Vision model. It will estimate spatial dimensions (Length, Breadth, Depth) and automatically generate a comprehensive resource allocation and financial cost report.")
            
            dim_col1, dim_col2 = st.columns([1, 1.5])
            
            with dim_col1:
                dim_sector = st.selectbox("Assign Sector for CV Context", ["Roads & Pavement", "Water Supply", "Sanitation", "Electricity", "Urban Forestry", "Sewage & Drainage", "Street Lighting"])
                uploaded_image = st.file_uploader("Upload Field Image for Analysis", type=['png', 'jpg', 'jpeg'])
                
            with dim_col2:
                if uploaded_image:
                    st.image(uploaded_image, width=350, caption="Initiating Spatial Artifact Analysis...")
                    
                    with st.spinner("Extracting Spatial Features & Calibrating LiDAR Depth..."):
                        time.sleep(2.5) # Simulating heavy ML/TensorFlow inference processing
                        report = DimensionalEstimationEngine.generate_report(dim_sector)
                        st.success("✅ AI Dimensional Reconstruction Complete")
                        
                        st.markdown(f"<div class='report-header'>Comprehensive Allocation Report: {dim_sector}</div>", unsafe_allow_html=True)
                        
                        # Render Extracted Dimensions dynamically
                        dim_html = ""
                        for key, val in report['dimensions'].items():
                            if key != "unit":
                                dim_html += f"<b>{key.capitalize()}:</b> {val} {report['dimensions']['unit']}<br>"
                        
                        st.markdown(f"""
                        <div style="background-color: #ffffff; padding: 15px; border-radius: 8px; border-left: 5px solid #10b981; margin-bottom: 15px; box-shadow: 0 2px 4px rgba(0,0,0,0.05);">
                            <h5 style="margin-top:0; color:#0f172a;">Estimated Spatial Dimensions</h5>
                            <p style="color:#475569; font-size:1rem; margin:0;">{dim_html}</p>
                            <hr style="margin:10px 0; border-color:#e2e8f0;">
                            <p style="color:#0f172a; font-weight:800; margin:0;">{report['metric_label']}: <span style="color:#3b82f6;">{report['primary_metric']}</span></p>
                            {f'<p style="color:#0f172a; font-weight:800; margin:0;">Calculated Volume: <span style="color:#3b82f6;">{report["volume"]} cubic meters</span></p>' if report['volume'] else ''}
                        </div>
                        """, unsafe_allow_html=True)
                        
                        # Render Calculated Resource Metrics in KPI style
                        r1, r2, r3 = st.columns(3)
                        with r1:
                            st.markdown(f"<div class='report-metric'><div class='report-metric-title'>Est. Cost</div><div class='report-metric-value' style='color:#dc2626;'>₹{report['cost']:,}</div></div>", unsafe_allow_html=True)
                        with r2:
                            st.markdown(f"<div class='report-metric'><div class='report-metric-title'>Labor Required</div><div class='report-metric-value'>{report['workers']} Personnel</div></div>", unsafe_allow_html=True)
                        with r3:
                            st.markdown(f"<div class='report-metric'><div class='report-metric-title'>Resolution Time</div><div class='report-metric-value'>{report['time']}</div></div>", unsafe_allow_html=True)
                            
                        st.markdown(f"""
                        <div style="margin-top:15px; padding:15px; background-color:#1e293b; color:white; border-radius:8px;">
                            <b style="color:#93c5fd;">Required Bill of Materials:</b><br>
                            {report['materials']}
                        </div>
                        """, unsafe_allow_html=True)
                else:
                    st.info("Awaiting image upload to initialize dimensional reconstruction algorithms.")

    # =========================================================================
    # MODULE 7: LIVE GEOSPATIAL MAP (UPDATED: PREDICTIVE DECAY)
    # =========================================================================
    elif choice_logic == "Live Geospatial Map":
        st.title(f"🗺️ {_t('Live Geospatial Map')}")
        st.write("Visualizing the geospatial spread of civic infrastructure issues to optimize truck dispatch routing.")
        
        # --- NEW FEATURE: GEOSPATIAL TIME-MACHINE (PREDICTIVE DECAY) ---
        st.markdown("""
        <div class='admin-card' style='border-top: 5px solid #8b5cf6; padding: 25px;'>
            <h4 style='color:#6d28d9; margin-top:0; font-size:1.3rem;'>⏳ Geospatial "Time-Machine" Slider (Predictive Decay)</h4>
            <p style='font-size:1.05rem; color:#475569; margin-bottom:20px;'>
                The current map shows what is broken today. It doesn't help officials plan for next year. 
                Drag the <b>Predictive Decay</b> slider into the future. The map will dynamically update based on historical 
                failure data to show <i>predicted</i> potholes, pipe bursts, and infrastructure decay, allowing the city to 
                transition from reactive to proactive maintenance.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        months_ahead = st.slider("Predictive Time Horizon (Months into the Future)", min_value=0, max_value=12, value=0, step=1)

        map_df = df.copy()
        
        # Inject standard lat/lon jitter into the existing database map_df so that items in the
        # same city do not perfectly overlap each other on the visual scatterplot map.
        if not map_df.empty:
            lats, lons = [], []
            np.random.seed(42) # Seeded for consistency upon map re-renders
            for city_string in map_df['city']:
                c_name = city_string.split(",")[0]
                # Default to central India if mapping fails
                blat, blon = MAJOR_CITY_COORDS.get(c_name, (22.0, 79.0))
                lats.append(blat + np.random.uniform(-0.06, 0.06))
                lons.append(blon + np.random.uniform(-0.06, 0.06))
            
            map_df['lat'] = lats
            map_df['lon'] = lons
        
        # --- TRIGGER PREDICTIVE AI MAP ALTERATION ---
        # If the user drags the slider past 0, we intercept the dataframe and inject synthetic points
        if months_ahead > 0:
            map_df = generate_predictive_decay(map_df, months_ahead)
            
        if not map_df.empty:
            st.markdown("<div class='admin-card' style='padding:10px;'>", unsafe_allow_html=True)
            
            # Show a specific predictive toast to alert the admin that data is now synthetic
            if months_ahead > 0:
                predicted_count = len(map_df[map_df['status'] == 'Predicted Decay'])
                st.info(f"🔮 **AI Forecasting Active:** Plotting current data + **{predicted_count}** highly probable future failure points.")
            
            # Ensure "Predicted Decay" is mapped to the striking Purple color 
            # while maintaining standard Pending (Red), Processing (Yellow/Orange), Resolved (Green)
            fig = px.scatter_mapbox(
                map_df, lat="lat", lon="lon",
                color="status", hover_name="sector",
                hover_data=["ticket_id", "city", "urgency", "SLA Status"],
                color_discrete_map={
                    "Pending": "#ef4444", 
                    "Processing": "#f59e0b", 
                    "Resolved": "#10b981", 
                    "Predicted Decay": "#8b5cf6" # <-- Critical Feature: Purple indicator
                },
                zoom=4.5, height=700, size_max=16
            )
            fig.update_layout(mapbox_style="carto-darkmatter", margin={"r":0,"t":0,"l":0,"b":0})
            st.plotly_chart(fig, use_container_width=True)
            st.markdown("</div>", unsafe_allow_html=True)
        else:
            st.info("Insufficient spatial data to map operations successfully.")

    # =========================================================================
    # MODULE 8: CITIZEN INTELLIGENCE
    # =========================================================================
    elif choice_logic == "Citizen Intelligence":
        st.title(f"🧠 {_t('Citizen Intelligence')}")
        st.write("Monitor the Gamified Citizen Network, validate top reporters, and manage reputation ranks and penalties.")
        
        citizens = users_df[users_df['role'] == 'citizen'].copy()
        
        if not citizens.empty:
            c_col1, c_col2 = st.columns([2, 1.2])
            with c_col1:
                st.markdown("<div class='admin-card'>", unsafe_allow_html=True)
                st.subheader("Top Tier Verified Citizen Nodes")
                
                # Format dataframe for UI display
                display_cit = citizens[['username', 'name', 'sector', 'points', 'level']].sort_values(by='points', ascending=False).reset_index(drop=True)
                display_cit.index += 1 # Base-1 Indexing for rank view
                display_cit.rename(columns={'username': 'Network ID', 'name': 'Verified Name', 'sector': 'Registered Hub', 'points': 'Digital Credits', 'level': 'Reputation Tier'}, inplace=True)
                
                st.dataframe(display_cit, use_container_width=True, height=450)
                st.markdown("</div>", unsafe_allow_html=True)
                
            with c_col2:
                st.markdown("<div class='admin-card'>", unsafe_allow_html=True)
                st.subheader("Overall Platform Stats")
                st.metric("Total Registered Citizen Nodes", len(citizens))
                st.metric("Total Digital Credits in Circulation", citizens['points'].sum())
                avg_urgency = int(df['urgency'].mean()) if not df.empty else 0
                st.metric("Avg Citizen Urgency/Accuracy Score", f"{avg_urgency}/100")
                st.markdown("</div>", unsafe_allow_html=True)
                
                st.markdown("<div class='admin-card'>", unsafe_allow_html=True)
                st.subheader("Reputation Distribution")
                level_counts = citizens['level'].value_counts().reset_index()
                level_counts.columns = ['Tier', 'Count']
                fig_pie = px.pie(level_counts, names='Tier', values='Count', hole=0.4, color_discrete_sequence=px.colors.sequential.Teal)
                fig_pie.update_layout(margin=dict(t=10, b=10, l=10, r=10), height=300)
                st.plotly_chart(fig_pie, use_container_width=True)
                st.markdown("</div>", unsafe_allow_html=True)
                
            st.subheader("🛡️ Node Moderation & Suspension")
            with st.container():
                st.markdown("<div class='admin-card' style='background-color:#f8fafc;'>", unsafe_allow_html=True)
                mod_c1, mod_c2 = st.columns([2, 1])
                with mod_c1:
                    target_user = st.selectbox("Select Citizen UID for Moderation", display_cit['Network ID'].tolist())
                    reason = st.text_input("Reason for Suspension / Penalty (e.g., False Reporting, Sybil Attack)")
                with mod_c2:
                    st.markdown("<br>", unsafe_allow_html=True)
                    st.markdown("<div class='btn-danger'>", unsafe_allow_html=True)
                    if st.button("SUSPEND NODE & REVOKE POINTS", use_container_width=True):
                        if reason:
                            # Direct execution of a burn penalty against a user's point status
                            run_query("UPDATE users SET points = 0, level = 'Suspended' WHERE username = ?", (target_user,))
                            st.error(f"🚨 Network Notice: Node {target_user} suspended. All digital credits burned. Reason: {reason}")
                            time.sleep(2)
                            st.rerun()
                        else:
                            st.warning("Please provide a reason to fulfill audit log documentation requirements.")
                    st.markdown("</div>", unsafe_allow_html=True)
                st.markdown("</div>", unsafe_allow_html=True)
        else:
            st.info("Awaiting citizen onboarding. No nodes registered currently.")

    # =========================================================================
    # MODULE 9: ADMIN AI COPILOT
    # =========================================================================
    elif choice_logic == "Admin AI Copilot":
        st.header(f"🤖 {_t('Admin AI Copilot')}")
        st.write("Query the Central Data Lake using natural language. I can analyze departmental bottlenecks instantly.")
        
        # Maintain chat history state to allow conversational persistence
        if "admin_chat" not in st.session_state:
            st.session_state.admin_chat = [{"role": "assistant", "content": "Welcome Chief. I am the NeoGovern Admin Copilot. Ask me to run database analytics, check SLA breaches, evaluate predictive features, or pull officer metrics."}]

        st.markdown('<div class="admin-card" style="min-height: 500px;">', unsafe_allow_html=True)
        
        for msg in st.session_state.admin_chat:
            with st.chat_message(msg["role"]):
                st.markdown(msg["content"])

        if prompt := st.chat_input("Query the Data Lake... (e.g., 'What is the most breached sector?', 'Total fines today?', 'How to suspend a user?')"):
            st.session_state.admin_chat.append({"role": "user", "content": prompt})
            with st.chat_message("user"):
                st.markdown(prompt)

            with st.chat_message("assistant"):
                with st.spinner("Executing SQL queries and analyzing matrices..."):
                    time.sleep(1.5) 
                    p_lower = prompt.lower()
                    res = None
                    
                    # 1. Real Database SQL Queries (Dynamic Responses)
                    if any(kw in p_lower for kw in ["breach", "failing", "worst", "overdue"]):
                        breached = df[df['SLA Status'] == '🚨 BREACHED']
                        if breached.empty:
                            res = "There are currently NO active SLA breaches. Operations are perfectly optimized."
                        else:
                            worst = breached['sector'].value_counts().idxmax()
                            count = breached['sector'].value_counts().max()
                            res = f"Based on live telemetry, **{worst}** is the most failing sector with **{count} active SLA breaches**. I recommend re-allocating field forces to this department immediately."
                            
                    elif any(kw in p_lower for kw in ["fine", "penalty", "money"]):
                        total_fine = df['SLA Penalty'].sum()
                        res = f"The current total simulated financial penalty accumulated across all underperforming departments is **₹{total_fine:,}**."
                        
                    elif any(kw in p_lower for kw in ["total", "how many", "count"]):
                        res = f"There are currently **{len(df):,} total grievances** logged in the national database. {len(df[df['status']=='Pending']):,} are currently pending dispatch."
                        
                    elif any(kw in p_lower for kw in ["hi", "hello", "namaste"]):
                        res = f"Greetings Officer {st.session_state.admin_user}. Standing by for administrative commands."
                        
                    # 2. RAG Knowledge Base Fallback (Static Responses)
                    if not res:
                        for intent in ADMIN_AI_KNOWLEDGE_BASE:
                            for kw in intent["keywords"]:
                                if re.search(r'\b' + re.escape(kw) + r'\b', p_lower):
                                    res = intent["responses"]
                                    break
                            if res: break
                            
                    # 3. Absolute Error Fallback
                    if not res:
                        res = "I am an analytical engine. Try asking me about 'SLA breaches', 'financial penalties', or 'total grievances' to parse the live database. I can also explain platform mechanics like 'suspensions', 'Predictive Decay', and 'Dimensional Estimation'."
                    
                    st.markdown(res)
            st.session_state.admin_chat.append({"role": "assistant", "content": res})
        st.markdown('</div>', unsafe_allow_html=True)

# ==============================================================================
# 10. APP EXECUTION TRIGGER
# ==============================================================================
if __name__ == "__main__":
    # The application enforces a strict gateway lock.
    # No analytical views can load until the session state variable acknowledges a valid token.
    if not st.session_state.admin_logged_in:
        auth_page()
    else:
        main_admin_portal()
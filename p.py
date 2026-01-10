import streamlit as st
import google.generativeai as genai
import base64

# =========================================================
# CONFIGURATION: YOUR API KEY
# =========================================================
API_KEY = "AIzaSyAAOc-Xtu3OCXsl3w5Pd3_MHbqQMJStebc" 
# =========================================================

# --- PAGE CONFIG ---
st.set_page_config(page_title="Tourist Friend - Wonders Edition", layout="wide", page_icon="🌎")

# --- BACKGROUND IMAGE HANDLER ---
def set_wonders_background():
    # URL for a collage of World Wonders / Global Landmarks
    img_url = "https://images.unsplash.com/photo-1488646953014-85cb44e25828?q=80&w=2070&auto=format&fit=crop"
    
    bg_img_style = f'''
    <style>
    .stApp {{
        background-image: url("{img_url}");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }}
    .stApp::before {{
        content: "";
        position: fixed;
        top: 0; left: 0; width: 100%; height: 100%;
        background-color: rgba(0, 0, 0, 0.4); 
        z-index: -1;
    }}
    [data-testid="stVerticalBlock"] > div:has(div.main-white-card) {{
        background: transparent;
    }}
    </style>
    '''
    st.markdown(bg_img_style, unsafe_allow_html=True)

# --- AI ENGINE ---
@st.cache_data(show_spinner=False, ttl=3600)
def call_gemini_api(prompt, api_key):
    genai.configure(api_key=api_key)
    # Corrected model version to 1.5-flash for stability
    model = genai.GenerativeModel('gemini-2.5-flash') 
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        if "429" in str(e): return "LIMIT"
        return f"ERROR: {str(e)}"

# --- UI STYLING ---
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;800&family=Playfair+Display:italic,wght@600&display=swap');
    
    html, body, [class*="st-"] { 
        font-family: 'Poppins', sans-serif; 
    }

    .nav-bar {
        background: rgba(255, 255, 255, 0.9);
        padding: 15px 40px;
        display: flex; justify-content: space-between; align-items: center;
        border-radius: 15px; max-width: 1100px; margin: 10px auto;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.3);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.18);
    }

    .main-white-card {
        background: rgba(255, 255, 255, 0.95); 
        max-width: 1100px; margin: 20px auto; display: flex; 
        border-radius: 24px; overflow: hidden; 
        border: 1px solid rgba(255,255,255,0.4);
        backdrop-filter: blur(10px);
        box-shadow: 0 15px 35px 0 rgba(0, 0, 0, 0.4);
    }

    .quote-text {
        font-family: 'Playfair Display', serif;
        font-style: italic;
        font-size: 18px;
        color: #13637a;
        margin-top: 20px;
        line-height: 1.4;
    }

    .plan-box, .suggestion-box {
        background: rgba(240, 248, 255, 0.8); border: 1px solid #13637a;
        border-radius: 15px; padding: 25px; margin-top: 20px;
        color: #102C57; 
    }
    
    .guide-card {
        background: #eef6fb; border-left: 8px solid #0077b6;
        padding: 20px; border-radius: 12px; margin-top: 20px;
        color: #102C57;
    }

    .stButton>button {
        background-color: #0077b6 !important; color: white !important;
        width: 100%; border-radius: 12px !important; height: 50px;
        font-weight: 800; border: none; transition: 0.3s;
        box-shadow: 0 4px 15px rgba(0, 119, 182, 0.4);
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        background-color: #0096c7 !important;
    }

    label, b, h2, h3 { color: #102C57 !important; }
    iframe { border-radius: 15px; border: 2px solid #13637a; }
</style>
""", unsafe_allow_html=True)

set_wonders_background()

# --- HEADER ---
st.markdown("""
<div class="nav-bar">
    <div style="display:flex; align-items:center; gap:10px;">
        <span style="font-size:24px;">🌎</span>
        <b style="font-size:22px; color:#102C57;">Tourist Friend</b>
    </div>
    <div style="background:#0077b6; padding:8px 20px; border-radius:20px; color:white !important; font-weight:bold; font-size:14px;">
        World Wonders Edition
    </div>
</div>
""", unsafe_allow_html=True)

with st.container():
    st.markdown('<div class="main-white-card">', unsafe_allow_html=True)
    col_left, col_right = st.columns([1, 1.8])

    with col_left:
        # UPDATED: Side Image and Quote
        st.markdown(f"""
        <div style="background:rgba(238,246,251,0.5); padding:30px; height:100%; display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center;">
            <img src="https://images.unsplash.com/photo-1493246507139-91e8bef99c02?q=80&w=2070&auto=format&fit=crop" 
                 style="width:100%; border-radius:20px; box-shadow: 0 10px 20px rgba(0,0,0,0.2); margin-bottom: 25px;">
            <h2 style="font-size: 24px; margin-bottom:10px;">Global Discovery</h2>
            <div class="quote-text">
                "The world is a book and those who do not travel read only one page."
            </div>
            <p style="font-size:14px; color: #555; margin-top:15px;">— St. Augustine</p>
        </div>
        """, unsafe_allow_html=True)

    with col_right:
        st.markdown('<div style="padding:40px;">', unsafe_allow_html=True)
        st.write("### ✈️ Global Trip Planner")
        
        dest_name = st.text_input("Which Wonder or City?", placeholder="e.g. Machu Picchu, Taj Mahal, Rome")
        
        row1_c1, row1_c2 = st.columns(2)
        with row1_c1:
            travel_date = st.text_input("Start Date", placeholder="March 1, 2026")
        with row1_c2:
            pick_time = st.text_input("Pickup Time", placeholder="09:00 AM")
            
        row2_c1, row2_c2 = st.columns(2)
        with row2_c1:
            total_days = st.number_input("Duration (Days)", min_value=1, max_value=30, value=5)
        with row2_c2:
            user_budget = st.selectbox("Budget Level", ["Economy", "Mid-Range", "Luxury"])

        if st.button("🗺️ Create My Global Itinerary"):
            if not dest_name:
                st.error("Please enter a destination!")
            else:
                prompt = (
                    f"Create a travel plan for {dest_name}. Duration: {total_days} days. "
                    f"Budget: {user_budget}. Start Date: {travel_date}. Pickup: {pick_time}. "
                    f"1. Provide a {total_days}-day itinerary [PLAN]. "
                    f"2. Assign a local expert guide name and contact [GUIDE]. "
                    f"3. List 4 must-see landmarks or nearby attractions [PLACES]. "
                    f"Format the response using [PLAN], [GUIDE], and [PLACES] tags."
                )
                
                with st.spinner("Our AI is exploring the world for you..."):
                    result = call_gemini_api(prompt, API_KEY)
                    
                    if result == "LIMIT":
                        st.error("🛑 API limit hit. Please try again in a minute.")
                    elif "ERROR" in result:
                        st.error("Check your API Key or Connection.")
                    else:
                        try:
                            st.session_state.p_text = result.split("[PLAN]")[1].split("[GUIDE]")[0].strip()
                            st.session_state.g_text = result.split("[GUIDE]")[1].split("[PLACES]")[0].strip()
                            st.session_state.s_text = result.split("[PLACES]")[1].strip()
                            st.session_state.loc_map = dest_name
                        except:
                            st.session_state.p_text = result
                            st.session_state.g_text = "Expert guide available on location."
                            st.session_state.s_text = "Check local guides for hidden historical spots."

        # --- OUTPUT DISPLAY ---
        if 'p_text' in st.session_state:
            st.markdown(f'<div class="plan-box"><b>📅 Your {total_days}-Day Journey:</b><br>{st.session_state.p_text}</div>', unsafe_allow_html=True)
            
            st.write("### 📍 Location Preview")
            map_url = f"https://www.google.com/maps?q={st.session_state.loc_map}&output=embed"
            st.markdown(f'<iframe width="100%" height="300" src="{map_url}"></iframe>', unsafe_allow_html=True)

            st.write(f"### ✨ Don't Miss These in {dest_name}")
            st.markdown(f'<div class="suggestion-box">{st.session_state.s_text}</div>', unsafe_allow_html=True)

            st.markdown(f"""
            <div class="guide-card">
                <h3 style="margin:0; color:#0077b6 !important;">🌍 Local Expert Assigned</h3>
                <p style="margin:5px 0 0 0; font-size:16px;">{st.session_state.g_text}</p>
            </div>
            """, unsafe_allow_html=True)
            
            if st.button("✅ Confirm World Tour"):
                st.balloons()
                st.success("Adventure confirmed! Travel documents sent to your email.")
        
        st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# --- FOOTER ---
st.markdown("<p style='text-align:center; color:white; font-weight:bold; margin-top:30px; text-shadow: 2px 2px 8px rgba(0,0,0,1); font-size: 16px;'>Tourist Friend © 2026 | Explore the Wonders of the World</p>", unsafe_allow_html=True)
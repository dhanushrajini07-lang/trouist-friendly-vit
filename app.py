import streamlit as st
import google.generativeai as genai
from datetime import datetime

# --- 1. INITIAL SETUP ---
st.set_page_config(page_title="Tourist Friend", page_icon="🗺️", layout="wide")

# Sidebar for API Key
with st.sidebar:
    st.title("🔧 Configuration")
    api_key = st.text_input("AIzaSyB08Vt7aLw8yBScAL4tM-2VP7L5okBxkek", type="password")
    st.info("Using Gemini 2.5 Flash for high-speed travel logic.")

# --- 2. THE INPUT FORM ---
st.title("🗺️ Tourist Friend: Professional Guide Assistant")
st.write("Manage tours, explain changes, and generate professional communication.")

with st.container(border=True):
    col1, col2, col3 = st.columns(3)
    
    with col1:
        tour_name = st.text_input("Tour Name", placeholder="e.g. Paris Sunset Cruise")
        tour_date = st.date_input("Tour Date", value=datetime.now())
        
    with col2:
        pickup_time = st.time_input("Scheduled Pickup Time")
        issue_type = st.selectbox("Issue Type", [
            "None - General Info", 
            "Traffic Delay", 
            "Weather Change", 
            "Vehicle Maintenance", 
            "Route Optimization"
        ])
        
    with col3:
        new_pickup_time = st.time_input("Revised Pickup Time (If changing)")
        msg_style = st.radio("Message Tone", ["Professional", "Friendly", "Urgent"])

# --- 3. AI LOGIC FUNCTIONS ---
def call_gemini(prompt):
    if not api_key:
        st.error("Please provide an API Key in the sidebar.")
        return None
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-2.5-flash') # Or gemini-2.0-flash
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        st.error(f"Error: {e}")
        return None

# --- 4. ACTION BUTTONS ---
tab1, tab2, tab3 = st.tabs(["✨ Smart Tour Details", "🕒 Pickup Change Explainer", "📧 Email Generator"])

with tab1:
    if st.button("Generate Tour Highlights"):
        prompt = f"Act as a local tour guide. Provide a 3-bullet point 'Smart Detail' summary for a tour named '{tour_name}'. Make it sound exciting and informative."
        result = call_gemini(prompt)
        if result:
            st.info(result)

with tab2:
    if st.button("Explain Time Change"):
        prompt = f"""
        A tour guest was scheduled for pickup at {pickup_time} but it is now changed to {new_pickup_time}.
        The reason is {issue_type}. 
        Write a polite 2-sentence explanation for the guest that sounds professional and minimizing frustration.
        Tone: {msg_style}
        """
        result = call_gemini(prompt)
        if result:
            st.warning(result)

with tab3:
    if st.button("Generate Full Customer Email"):
        prompt = f"""
        Write a professional email to a tourist.
        Tour: {tour_name}
        Date: {tour_date}
        Final Pickup Time: {new_pickup_time if issue_type != 'None - General Info' else pickup_time}
        Status: {'Update regarding your pickup' if issue_type != 'None - General Info' else 'Your tour confirmation'}
        Tone: {msg_style}
        Include the smart details and a polite closing.
        """
        result = call_gemini(prompt)
        if result:
            st.text_area("Copy/Paste Email Body:", value=result, height=300)

# --- 5. FOOTER ---
st.caption("Tourist Friend v1.0 | Built with Streamlit & Gemini AI")
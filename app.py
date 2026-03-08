import streamlit as st
from src.recommender import get_bible_recommendations

st.set_page_config(
    page_title="Bible Verse Recommender",
    page_icon="📖",
    layout="centered"
)

# Custom CSS for a clean, premium look
st.markdown("""
<style>
    .stApp {
        background-color: #FAFAFA;
    }
    .stButton>button {
        width: 100%;
        border-radius: 8px;
        background-color: #2E4053;
        color: white;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        background-color: #1A252F;
        border-color: #1A252F;
        color: white;
    }
    h1, h2, h3 {
        color: #2E4053;
        font-family: 'Inter', sans-serif;
    }
    .verse-card {
        background: white;
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.05);
        margin-bottom: 20px;
        border-left: 4px solid #3498DB;
    }
    .analysis-container {
        background: #F4F6F6;
        padding: 20px;
        border-radius: 12px;
        margin-bottom: 30px;
        border: 1px solid #E5E8E8;
    }
</style>
""", unsafe_allow_html=True)

st.title("📖 Bible Verse Recommender")
st.markdown("Find peace, guidance, and wisdom tailored to your current life situation. Share what you're going through, and let's find parallels in Scripture.")

with st.form("user_input_form"):
    st.subheader("Your Situation & Feelings")
    
    situation = st.text_area(
        "What situation are you currently facing or what goal are you trying to achieve?",
        placeholder="e.g., I'm starting a new job and feeling quite anxious about my capabilities...",
        height=100
    )
    
    emotions = st.text_input(
        "What emotions are you primarily feeling?",
        placeholder="e.g., Anxious, excited, overwhelmed, hopeful"
    )
    
    st.markdown("**(Optional)** Is there any past trauma or deeply held belief contributing to this?")
    background = st.text_area(
        "Background contextual information",
        placeholder="e.g., I had a harsh boss in the past which makes me doubt my skills now.",
        height=80
    )
    
    submitted = st.form_submit_button("Find My Verses")

if submitted:
    if not situation and not emotions:
        st.warning("Please provide at least a situation or some emotions you are feeling.")
    else:
        with st.spinner("Analyzing your situation and seeking biblical wisdom..."):
            try:
                # Combine inputs
                full_context = f"Situation/Goal: {situation}\nEmotions: {emotions}\nBackground Context: {background}"
                
                # Fetch recommendations
                result = get_bible_recommendations(full_context)
                
                if result:
                    st.success("Analysis complete.")
                    
                    # Display Analysis
                    st.markdown("### 🔍 Compassionate Analysis")
                    st.markdown(f"<div class='analysis-container'>{result.analysis}</div>", unsafe_allow_html=True)
                    
                    # Display Verses
                    st.markdown("### 🌿 Recommended Passages")
                    for verse in result.verses:
                        st.markdown(f"""
                        <div class='verse-card'>
                            <h4>{verse.reference}</h4>
                            <p><strong>NIVUK:</strong> <em>"{verse.text_nivuk}"</em></p>
                            <p><strong>NKJV:</strong> <em>"{verse.text_nkjv}"</em></p>
                            <p style='color: #5D6D7E; font-size: 0.9em; margin-top: 10px;'><strong>Why this helps:</strong> {verse.explanation}</p>
                        </div>
                        """, unsafe_allow_html=True)
                        
            except Exception as e:
                st.error(f"An error occurred while generating recommendations: {str(e)}")

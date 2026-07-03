import streamlit as st
from groq import Groq
import os

# Page Title & Styling
st.set_page_config(page_title="AI Citizen Remark Enhancer", page_icon="??")
st.title("?? AI Citizen Remark Enhancer")
st.write("Citizen ka remark yahan dalein, AI use automatic correct aur professional bana dega.")

# Server se API Key uthana (Deployment ke waqt kaam aayega)
api_key = os.environ.get("GROQ_API_KEY")

if not api_key:
    st.warning("Please configure GROQ_API_KEY in environment variables.")
else:
    client = Groq(api_key=api_key)

    # User Input Box
    raw_remark = st.text_area("Enter Citizen Remark (Hindi, English or Hinglish):", placeholder="Example: road me bhaut bada khada hai gadi gir jati hai...")

    if st.button("Enhance Remark ?"):
        if raw_remark.strip() == "":
            st.error("Please enter a valid remark!")
        else:
            with st.spinner("AI is processing..."):
                # System instructions for the AI
                prompt = f"""
                You are an AI assistant for a government/citizen portal. 
                Your job is to take a citizen's complaint or remark, correct any spelling mistakes, 
                improve the grammar, and rewrite it into a clear, professional, and formal remark.
                
                Rules:
                1. If the input is in Hindi (or Hinglish), output the enhanced remark in clean, professional Hindi (Devanagari script).
                2. If the input is in English, output the enhanced remark in clean, professional English.
                3. Do not change the original meaning or core issue of the complaint.
                4. Provide ONLY the final enhanced remark. No extra text, no explanations.

                Citizen Remark: "{raw_remark}"
                Enhanced Remark:
                """

                try:
                    # Using Llama 3 model which is extremely fast and free on Groq
                    completion = client.chat.completions.create(
                        model="llama3-8b-8192",
                        messages=[{"role": "user", "content": prompt}],
                        temperature=0.3,
                    )
                    
                    enhanced_text = completion.choices[0].message.content.strip()
                    
                    # Output Show Karna
                    st.success("Remark Enhanced Successfully!")
                    st.subheader("Corrected & Professional Remark:")
                    st.write(enhanced_text)
                    
                except Exception as e:
                    st.error(f"Error: {str(e)}")

import streamlit as st
import whisper
import os
import tempfile

st.set_page_config(page_title="AAC File Transcriber", page_icon="🎙️")
st.title("🎙️ AAC Audio Transcriber")
st.markdown("Upload AAC file and AI will translate to text")

@st.cache_resource

def load_model():
    return whisper.load_model("base")

model = load_model()

uploaded_file = st.file_uploader("Choose an AAC File", type=["aac"])

if uploaded_file is not None:
    st.audio(uploaded_file, format='audio/aac')
    
    if st.button("Transcribe Audio"):
        with st.spinner("Analyzing audio..."):
            # Create a temporary file that won't conflict with others
            with tempfile.NamedTemporaryFile(delete=False, suffix=".aac") as tmp_file:
                tmp_file.write(uploaded_file.getbuffer())
                tmp_path = tmp_file.name  # Get the full path to the temp file
            
            try:
                # Transcribe using the temporary path
                result = model.transcribe(tmp_path)
                
                st.success("Transcription Complete!")
                st.write(result["text"])
                
                st.download_button("Download Text", result["text"], "transcription.txt")
                
            except Exception as e:
                st.error(f"Transcription error: {e}")
            
            finally:
                # Manually delete the temp file after transcription
                if os.path.exists(tmp_path):
                    os.remove(tmp_path)

            # with open(temp_filename, "wb") as f:
            #     f.write(uploaded_file.getbuffer())
            
            # result = model.transcribe("temp_audio.aac")

            # st.success("Transcribe Completed")
            # st.markdown("### Result")
            # st.write(result["text"])

            # st.download_button(
            #     label="Download",
            #     data=result["text"],
            #     file_name="transcribe.txt",
            #     mime="text/plain"
            # )

            # os.remove("temp_audio.aac")


# python -m streamlit run app.py
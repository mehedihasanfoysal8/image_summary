import streamlit as st
from PIL import Image
from api_calling import audio_transcription, notes_generate, quiz_generator
# app config

st.set_page_config(page_title="Note Summary and Quiz Generator", page_icon="🤖")

# APP title and description

st.title("Note Summary and Quiz Generator", anchor=False,)
st.write("Upload your notes and get a summary along with quiz questions!")

# App Sidebar

with st.sidebar:
    st.title("Controls")


    images = st.file_uploader("Upload Images", 
                              accept_multiple_files=True, 
                              type=["jpg", "png", "jpeg"])
    
    pil_images = []

    for img in images:
        pil_img = Image.open(img)
        pil_images.append(pil_img)

    
    if images:
        
        if len(images)>3:
            st.error("Upload at max 3 images")
        else:
            st.subheader("Upload images")

            col = st.columns(len(images), border=True, vertical_alignment="center")

            for i, img in enumerate(images):
                with col[i]:
                    st.image(img)
    
    selected_option = st.selectbox("Enter the difficulty of you quiz", 
                                   ("Easy", "Medium", "Hard"),
                                   index=None)
    
    pressed = st.button("Click the button to initiate AI", type="primary", width="stretch")



if pressed:

    if not images:
        st.error("You must upload 1 image")

    if not selected_option:
        st.error("You must select a difficulty")

    
    if images and selected_option:
        
        # Note

        with st.container(border=True):
            st.subheader("Your Note", anchor=False)
            
            with st.spinner("Generating your note..."):
                generated_notes = notes_generate(pil_images)
                st.markdown(generated_notes)

        # Audio

        with st.container(border=True):
            st.subheader("Your Audio", anchor=False)

            with st.spinner("Generating your audio..."):
                generated_notes = generated_notes.replace("#","")
                generated_notes = generated_notes.replace("*","")
                generated_notes = generated_notes.replace("-","")
                generated_notes = generated_notes.replace("`","")


                audio_transcript = audio_transcription(generated_notes)
                st.audio(audio_transcript)

        # Quiz

        with st.container(border=True):
            st.subheader(f"Quiz ({selected_option}) Difficulty")

            #the portion below will be replaced by API Call 

            with st.spinner("AI is generating the quizzes"):
                quizzes = quiz_generator(pil_images,selected_option)
                st.markdown(quizzes)
    
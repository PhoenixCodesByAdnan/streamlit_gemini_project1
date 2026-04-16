import streamlit as st
from api_calling import note_generator,audio_transcription,quiz_generator
from PIL import Image



#title
st.title ("Note Summary and quiz generator")
st.markdown("Upload upto 3 images to generate Note summary and quiz")
st.divider()

# with use korsi ja dibo sob sidebar e jabe!
with st.sidebar:
    st.header("Ja chao tai dibo")
    # imag eniye kaj korsi
    images =st.file_uploader(
        "upload the photos of your note",
        type=['jpg','jpeg','png'],
        accept_multiple_files=True
    )
    pil_images=[]
    
    for img in images:
          pil_img = Image.open(img)
          pil_images.append(pil_img)


    if images:
        if len(images)>3:
            st.error("Upload max limit is 3")
        else:
            st.subheader("Apnar upload kora image egulu")
            col =st.columns (len(images))

           
            for i,img in enumerate(images):
                with col[i]:
                    st.image(img)
    # difficulty 

    selected_option = st.selectbox("Enter the difficulty of the Quiz to test yourself",
                 ("Easy","Medium","Hard"),
                 index =None
                 )
    if selected_option:
        st.markdown(f"you selected option for the quiz is :**{selected_option}**")
    ##else:
     #   st.error("you must choose the difficulty")
    
    
    pressed = st.button("**AI er answer jante ekhane chap din**","spinner",type="primary")

if pressed:
    if not images : 
        st.error("Please upload image/s")
    if not selected_option:
        st.error("You must select a difficulty")

    if images and selected_option:
        #note 

        with st.container(border=True):
            st.subheader("Your note or image description:")

            #the portion bellow will be replaced by API Call
            with st.spinner("AI tomar kaj kortese dhoirjo dhoro"):
                generated_notes = note_generator(pil_images)
                st.markdown(generated_notes)




        #audio trans
        with st.container(border=True):
            st.subheader("Audio te shunon:")

            #the portion bellow will be replaced by API Call

            with st.spinner("Ai is working like Phoenix"):

                #clearing markdown
                generated_notes = generated_notes.replace("#","")
                generated_notes = generated_notes.replace("*","")
                generated_notes = generated_notes.replace("-","")
                generated_notes = generated_notes.replace("'","")
                audio_transcript = audio_transcription(generated_notes)
                st.audio(audio_transcript)

        #quiz
        with st.container(border=True):
            st.subheader(f"Quiz **{selected_option}** Difficulty")

            #the portion bellow will be replaced by API Call

            with st.spinner("AI tomar quiz banacche daraw baccha"):
                quizzes =quiz_generator(pil_images,selected_option)
                st.markdown(quizzes)


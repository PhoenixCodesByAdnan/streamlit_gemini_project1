from google import genai
from dotenv import load_dotenv
from gtts import gTTS
import os,io


# loading the environment variable
load_dotenv()
my_api_key = os.getenv("GEMINI_API_KEY")

#intializing a client
client = genai.Client(api_key=my_api_key)


#note generator
def note_generator(images):
    prompt  ="""Summarize the picture in note format at max 100 words,
    make sure to add neccerary markdown to differentiate different section. The whole information will be
    on Bnagla and simple easy to explain bangla """

    response = client.models.generate_content(
        model ="gemini-3-flash-preview",
        contents =[images, prompt]
    )
    return response.text




#audio niye kaj

def audio_transcription(text):
    speech = gTTS(text, lang='bn',slow=False)
    audio_buffer = io.BytesIO()
    speech.write_to_fp(audio_buffer)
    return audio_buffer
    
    
def quiz_generator(image,difficulty):
    prompt  =f"Generate 3 quizzes based on the {difficulty} level. make sure to add a markdown to diffentiate the options. Add correct answers too after the quiz "

    response = client.models.generate_content(
        model ="gemini-3-flash-preview",
        contents =[image, prompt]
    )
    return response.text


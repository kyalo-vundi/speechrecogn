import streamlit as st
import speech_recognition as sr
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
import string
import traceback
import sys

# Debugging: Print Python and package versions
print(f"Python version: {sys.version}")
try:
    import streamlit
    import speech_recognition
    print(f"Streamlit version: {streamlit.__version__}")
    print(f"SpeechRecognition version: {speech_recognition.__version__}")
except ImportError as e:
    print(f"Import error: {e}")

# Download NLTK data
try:
    nltk.data.find('tokenizers/punkt')
    nltk.data.find('corpora/stopwords')
    nltk.data.find('corpora/wordnet')
    print("NLTK resources found.")
except LookupError:
    print("Downloading NLTK resources...")
    nltk.download('punkt', quiet=True)
    nltk.download('stopwords', quiet=True)
    nltk.download('wordnet', quiet=True)

# Initialize speech recognizer
try:
    recognizer = sr.Recognizer()
    print("Speech recognizer initialized.")
except Exception as e:
    print(f"Error initializing speech recognizer: {e}")

# Preprocess text data
def preprocess_text(text):
    try:
        lemmatizer = WordNetLemmatizer()
        stop_words = set(stopwords.words('english'))
        tokens = word_tokenize(text.lower())
        tokens = [lemmatizer.lemmatize(token) for token in tokens if token not in string.punctuation and token not in stop_words]
        return tokens
    except Exception as e:
        print(f"Error in preprocess_text: {e}")
        return []

# Simple chatbot response
def chatbot_response(user_input):
    try:
        processed_input = preprocess_text(user_input)
        greetings = ['hello', 'hi', 'hey']
        if any(token in processed_input for token in greetings):
            return "Hi! How can I help you today?"
        elif 'weather' in processed_input:
            return "I’m not connected to a weather API, but I can chat about sunny vibes!"
        elif 'name' in processed_input:
            return "I’m Grok, your friendly AI assistant!"
        else:
            return "Hmm, interesting! Can you tell me more?"
    except Exception as e:
        print(f"Error in chatbot_response: {e}")
        return "Sorry, something went wrong."

# Transcribe speech
def transcribe_speech():
    try:
        with sr.Microphone() as source:
            st.write("Listening... Speak clearly!")
            print("Adjusting for ambient noise...")
            recognizer.adjust_for_ambient_noise(source)
            audio = recognizer.listen(source, timeout=5)
            print("Processing audio...")
            text = recognizer.recognize_google(audio)
            st.write(f"Transcribed: {text}")
            return text
    except sr.WaitTimeoutError:
        return "No speech detected. Please try again."
    except sr.UnknownValueError:
        return "Sorry, I couldn’t understand the audio."
    except sr.RequestError:
        return "Speech recognition service is unavailable."
    except Exception as e:
        print(f"Error in transcribe_speech: {e}")
        return "Error processing speech."

# Streamlit app
def main():
    try:
        st.title("Speech-Enabled Chatbot")
        st.write("Type your message or click 'Speak' to use voice input.")
        print("Rendering Streamlit UI...")

        # Text input
        user_text = st.text_input("Enter your message:")
        if user_text:
            response = chatbot_response(user_text)
            st.write(f"*Chatbot:* {response}")

        # Speech input
        if st.button("Speak"):
            with st.spinner("Processing speech..."):
                transcribed_text = transcribe_speech()
                st.write(f"*You said:* {transcribed_text}")
                if not transcribed_text.startswith("Sorry") and not transcribed_text.startswith("No speech") and not transcribed_text.startswith("Error"):
                    response = chatbot_response(transcribed_text)
                    st.write(f"*Chatbot:* {response}")
    except Exception as e:
        print(f"Error in main: {e}")
        st.error(f"An error occurred: {e}")
        traceback.print_exc()

if __name__ == "__main__":
    try:
        print("Starting Streamlit app...")
        main()
    except Exception as e:
        print(f"Fatal error: {e}")
        traceback.print_exc()
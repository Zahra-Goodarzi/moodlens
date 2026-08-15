## This brings in the FastAPI framework. It is the tool used to create the web server, define the URLs, and handle incoming internet requests.
from fastapi import FastAPI
from transformers import pipeline

app = FastAPI(title="MoodLens AI")

# This block loads the AI model into the server's memory so it is ready to process text.
classifier = pipeline(
    "sentiment-analysis",  # what specific task it will be performing
    model="distilbert-base-uncased-finetuned-sst-2-english" # specifies the exact neural network to use
) 

# When someone visits the base URL of the app (a standard GET request), the root() function is triggered.
@app.get("/")
def root():
    return {"message": "MoodLens AI is running!"} # This acts as a simple welcome page to confirm the server is on


@app.get("/health") # This listens for GET requests at the /health URL path
def health():
    return {"status": "healthy"}
# Providing a health endpoint is a standard best practice in software engineering
# it allows automated infrastructure tools to periodically "ping" the server to ensure it hasn't crashed.

#POST requests are used when the user needs to send data to the server (in this case, the text they want analyzed)
@app.post("/analyze")
def analyze(text: str): # This function requires the user to submit a string of text
    result = classifier(text)[0] # It takes the user's text and feeds it directly into the AI model
 # The AI returns a list containing a dictionary ( [{'label': 'POSITIVE', 'score': 0.9876}]).The [0] extracts that dictionary so it can be used.

 # It structures the final response sent back to the user
    return {
        "text": text,  #The original text that was submitted
        "sentiment": result["label"],  # The AI's classification
        "confidence": round(result["score"], 4)  # The confidence score of the classification
    }
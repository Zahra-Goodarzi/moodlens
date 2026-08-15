# A Dockerfile is basically a recipe for creating a Docker image.

# This tells Docker to download a very lightweight, pre-configured operating system that already has Python version 3.11 installed.
FROM python:3.11-slim

# This creates a brand new folder inside your virtual computer named /app
# Tells Docker, "For all the next steps, pretend we are working inside this folder."
WORKDIR /app

# This copies your requirements.txt file from your real computer into the /app folder of the virtual computer.
# The little . at the end means "put it right here"
COPY requirements.txt . 

# This tells the virtual computer to read the requirements file and install all your AI and web server tools
# The --no-cache-dir part tells Python not to save the leftover download files, keeping your virtual computer's hard drive space free.
RUN pip install --no-cache-dir -r requirements.txt

# This copies your actual Python code (main.py) from your real computer into the virtual computer.
COPY main.py .

# It tells anyone (and any system) looking at this container, "Hey, the app inside here communicates through port 8000.
EXPOSE 8000

# This is the final command that runs when you turn the virtual computer on. It starts your Uvicorn server
# 0.0.0.0 tells the server to open its doors and accept connections from the outside world (so you can actually use the app!)
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]

#Docker will read these instructions and create an image.
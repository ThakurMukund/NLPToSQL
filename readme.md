## 🧠 NLP-to-SQL Co-pilot 🛠️

This is a **Minimum Viable Product (MVP)** application that translates natural language prompts into executable SQL queries based on a provided schema. It uses a **Python Flask** backend to securely interface with the **Google Gemini API** and a simple **HTML/JavaScript** frontend for the user interface.

### ⚠️ Security Warning (Developer Note)

As a best practice, **NEVER** execute the generated SQL against a production database without human review. This application is designed as a *developer co-pilot* to generate and explain queries, not as an automatic database executor.

---

### 🚀 Local Setup Guide

Follow these steps to get the application running on your local machine.

#### 1. Prerequisites

Before starting, ensure you have the following installed and set up:

* **Python 3.7+**
* **Google AI Studio API Key:** Get your key from [Google AI Studio](https://aistudio.google.com/).

#### 2. Project Structure

Ensure your project directory contains these three files:

/NLPToSQL ├── app.py # Flask backend (Handles API calls) ├── .env # Environment variables (Stores your secret API key) └── index.html # Frontend (HTML, CSS, JavaScript)


#### 3. Install Dependencies

Open your terminal in the project directory (`/NLPToSQL`) and install the necessary Python libraries:

```bash
pip install flask flask-cors google-generativeai python-dotenv
```

#### 4. Configure API Key
Create a file named .env in your project root directory and add your API key:
Replace YOUR_API_KEY_HERE with the key you obtained from Google AI Studio
GOOGLE_API_KEY=YOUR_API_KEY_HERE

#### 5. Ensure Model Compatibility
The Python code should use a standard, available model. Ensure this line in app.py is set to 'gemini-pro' to avoid 500 errors:
model = genai.GenerativeModel('gemini-pro')

▶️ How to Run the Application
This application requires two separate processes to run simultaneously: one for the backend server and one for the simple frontend file server.

Step 1: Start the Backend (API Server)
Open your first terminal and run the Flask application:

```bash
python app.py
```

Expected Output: You should see confirmation that the server is running on port 5000.

Keep this terminal running.

Step 2: Start the Frontend (Web Server)
Open a second, separate terminal, navigate to the same project directory, and run the simple Python HTTP server. This is necessary to avoid CORS issues.

Bash

# This command starts a web server on port 8000
python -m http.server 8000
Expected Output: You should see confirmation that the server is running on port 8000.

Step 3: Access the Application
Open your web browser and navigate to the frontend server address:

http://127.0.0.1:8000

📝 Usage
Schema Input: Paste your database schema (table names and column lists) into the Configuration area.

Prompt: Enter your natural language question in the chat box.

Generate: Click Send. The application will display the AI's explanation and the generated SQL query.

⚙️ Technologies Used
Backend: Python 3, Flask, flask-cors, python-dotenv

AI Model: Google Gemini

Frontend: HTML5, CSS3, JavaScript (Vanilla)

![Main application showing generated SQL](WorkingExample.gif)
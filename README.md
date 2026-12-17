# Smart Medicine Dispenser

A web-based medicine management system designed to support medication scheduling, dispensing status monitoring, and medication adherence tracking using Flask and Firebase.

## Features

- Medication scheduling for four daily time slots.
- Medicine dispensing status monitoring.
- Medication intake status tracking.
- Missed-dose alerts.
- Automatic dashboard refresh every three seconds.
- Firebase Realtime Database integration.

## Technologies Used

- Python
- Flask
- Firebase Realtime Database
- Firebase Admin SDK
- Pyrebase
- HTML, CSS and JavaScript
- Python-dotenv

## Installation

1. Clone the repository.
2. Create a Python virtual environment.
3. Install dependencies using `pip install -r requirements.txt`.
4. Configure Firebase environment variables in a local `.env` file.
5. Configure Firebase credentials where required.
6. Run `python app.py`.
7. Open `http://localhost:8080` in your browser.

## Security

Firebase credentials and environment configuration files are excluded from this repository to protect sensitive information.

## Project Status

Academic prototype for smart medication management. Production deployment requires additional authentication, security validation and testing.
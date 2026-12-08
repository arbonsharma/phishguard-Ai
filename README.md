PhishGuard AI – Intelligent Phishing Detection System

1. Project Overview

PhishGuard AI is a Python-based cybersecurity application designed to identify potential phishing websites and suspicious email messages.

The application analyzes URLs and email content using predefined detection rules. It calculates a risk score and provides an analysis result to help users identify potentially harmful online activity.

2. Project Objectives

Identify suspicious website URLs.

Detect phishing indicators in email content.

Calculate a risk score based on suspicious patterns.

Provide understandable detection results.

Develop an interactive cybersecurity analysis dashboard.

3. Key Features

URL Detection

Analyzes website URLs.

Checks for suspicious words and URL patterns.

Identifies IP-based URLs.

Checks for URL shorteners and missing HTTPS.

Email Detection

Analyzes email content.

Identifies urgent or threatening language.

Detects requests for sensitive information.

Checks for suspicious links and reward-related language.

Dashboard

Displays the number of URLs analyzed.

Displays the number of emails analyzed.

Tracks potential threats detected during the session.

4. Risk Classification

Risk Score

Classification

0–29

Low Risk

30–59

Medium Risk

60–100

High Risk

Risk scores are based on predefined rules and are not verified probabilities of phishing.

5. Technologies Used

Python

Streamlit

Regular Expressions

URL Parsing

Pandas

NumPy

Scikit-learn

Matplotlib

6. Project Structure

PhishGuard-AI/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── detectors/
│   ├── __init__.py
│   ├── url_detector.py
│   └── email_detector.py
│
└── venv/

The virtual environment is excluded from the GitHub repository.

7. Installation and Execution

Step 1: Clone the Repository

git clone YOUR_REPOSITORY_URL

Step 2: Open the Project Folder

cd PhishGuard-AI

Step 3: Create a Virtual Environment

python -m venv venv

Step 4: Activate the Environment (Windows PowerShell)

.\venv\Scripts\Activate.ps1

Step 5: Install Dependencies

pip install -r requirements.txt

Step 6: Run the Application

python -m streamlit run app.py

The application will open in your web browser.

8. Current Implementation

The current version uses a rule-based detection approach for URL and email analysis. It does not currently train or use a machine learning model or an external phishing dataset.

9. Future Enhancements

Integrate machine learning-based phishing detection.

Train models using publicly available phishing datasets.

Improve URL and email feature extraction.

Add database integration for scan history.

Improve detection accuracy through model evaluation.

Develop additional cybersecurity analysis features.

10. Disclaimer

PhishGuard AI is an educational cybersecurity prototype. Its results are based on predefined detection rules and should not be considered a guarantee that a website or email is safe or malicious.

11. Author

Developed as a Computer Science and Engineering project.
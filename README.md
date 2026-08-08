# 📧 Email Spam Detection using Django, Gmail API & Naive Bayes

## 📌 Project Overview

**Email Spam Detection** is a machine learning web application developed using **Python, Django, Multinomial Naive Bayes, and the Gmail API**.

The system classifies email messages as **Spam** or **Not Spam** using a trained Natural Language Processing (NLP) model. The application provides two separate detection workflows: users can manually paste an email for analysis, or connect their Gmail account and automatically analyze recent inbox messages.

The machine learning model is trained using the `spam.csv` dataset and uses **CountVectorizer** to convert email text into numerical features before classification with the **Multinomial Naive Bayes** algorithm.

---

## 🎯 Objectives

* Build an NLP-based email spam detection system.
* Train a Multinomial Naive Bayes classification model.
* Convert email text into numerical features using CountVectorizer.
* Develop a Django-based web interface.
* Provide manual email classification.
* Integrate Gmail using the Gmail API.
* Authenticate users securely using OAuth 2.0.
* Analyze recent Gmail inbox messages automatically.
* Display prediction confidence for classified emails.

---

## ⚙️ How the Program Works

The project begins by loading and preprocessing the spam email dataset. Email messages are cleaned and converted into numerical representations using **CountVectorizer**. The resulting features are used to train a **Multinomial Naive Bayes** classifier. After training, the model and vectorizer are saved as `model.pkl` and `vectorizer.pkl`. The Django application then loads these files and provides two independent prediction workflows. In the **Manual Check** section, users can paste an email message and receive a Spam or Not Spam prediction with a confidence score. In the **Gmail Inbox** section, users authenticate through Gmail OAuth 2.0, after which the Gmail API retrieves recent inbox messages and the trained model classifies each message automatically.

---

## 🧠 Machine Learning Workflow

```text
Spam Dataset
     ↓
Data Cleaning
     ↓
Remove Missing Values
     ↓
Remove Duplicate Emails
     ↓
Text Preprocessing
     ↓
CountVectorizer
     ↓
Train/Test Split
     ↓
Multinomial Naive Bayes
     ↓
Model Evaluation
     ↓
model.pkl + vectorizer.pkl
     ↓
Django Application
```

---

## 🛠️ Technologies Used

### Programming Language

* Python

### Machine Learning

* Scikit-learn
* Multinomial Naive Bayes
* CountVectorizer
* Natural Language Processing

### Web Development

* Django
* HTML
* CSS
* JavaScript

### Gmail Integration

* Gmail API
* Google OAuth 2.0
* Google Authentication Libraries

### Data Processing

* Pandas
* NumPy

### Model Serialization

* Pickle
* Joblib

---

## 🔍 Features

### 📊 Dashboard

* Project overview
* Manual prediction statistics
* Spam count
* Safe email count
* Spam percentage
* Machine learning model status

### ✍️ Manual Email Check

* Paste email content
* Analyze email instantly
* Spam / Not Spam classification
* Prediction confidence
* Clear input functionality
* Independent from Gmail

### 📩 Gmail Inbox Analysis

* Gmail OAuth authentication
* Read-only Gmail access
* Retrieve recent inbox messages
* Analyze email subject and content
* Spam / Not Spam classification
* Confidence score
* Spam statistics
* Safe email statistics
* Inbox refresh functionality

### 🧠 Machine Learning

* Multinomial Naive Bayes classifier
* CountVectorizer feature extraction
* Dataset preprocessing
* Model evaluation
* Saved trained model
* Saved vectorizer

---

## 📂 Project Structure

```text
Web-Gmail-Spam-API-NaiveBayes/
│
├── detector/
│   ├── migrations/
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── model/
│   ├── model.pkl
│   └── vectorizer.pkl
│
├── spam_detector/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── static/
│   └── detector/
│       ├── style.css
│       └── script.js
│
├── templates/
│   └── detector/
│       ├── base.html
│       ├── dashboard.html
│       ├── manual.html
│       └── gmail.html
│
├── .gitignore
├── manage.py
├── README.md
├── requirements.txt
├── spam.csv
└── train_model.py
```

---

## 📊 Dataset

The project uses the **SMS Spam Collection-style `spam.csv` dataset**, containing messages labeled as:

* `ham` → Legitimate message
* `spam` → Spam message

The dataset is processed before model training by:

1. Loading the CSV file.
2. Selecting the required message and label columns.
3. Removing missing values.
4. Removing duplicate messages.
5. Converting labels into numerical values.
6. Splitting the data into training and testing sets.
7. Vectorizing the text.
8. Training the Naive Bayes classifier.

---

## 🤖 Model

### Multinomial Naive Bayes

The project uses the **Multinomial Naive Bayes** algorithm because it is well suited for text classification problems.

The classifier learns the probability of different words occurring within spam and legitimate messages and uses these probabilities to classify new email content.

### Feature Extraction

`CountVectorizer` converts text into a matrix of token counts.

Example:

```text
"Congratulations you won a prize"
```

is transformed into numerical features that can be processed by the machine learning model.

---

## 📈 Model Evaluation

The training script evaluates the model using:

* Accuracy
* Confusion Matrix
* Precision
* Recall
* F1-Score

Run:

```bash
python train_model.py
```

The training script displays the evaluation results directly in the terminal.

---

## 📧 Gmail API Integration

The Gmail workflow uses the **Gmail API** with OAuth 2.0 authentication.

The application requests read-only Gmail access:

```text
https://www.googleapis.com/auth/gmail.readonly
```

The application:

1. Authenticates the Gmail account.
2. Retrieves recent inbox messages.
3. Extracts sender and subject information.
4. Extracts email content.
5. Passes the content through the trained model.
6. Displays the classification.
7. Displays the prediction confidence.

---

## 🔐 Gmail API Setup

### Step 1 — Create a Google Cloud Project

Create a project through Google Cloud Console.

### Step 2 — Enable Gmail API

Enable the **Gmail API** for the project.

### Step 3 — Configure OAuth Consent Screen

Configure the OAuth consent screen and add the required test user if the application is in testing mode.

### Step 4 — Create OAuth Credentials

Create an OAuth 2.0 Client ID for the application.

Download the credentials file and rename it:

```text
credentials.json
```

Place it in the project root:

```text
project/
├── credentials.json
├── manage.py
└── ...
```

### Step 5 — Run the Django application

```bash
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000/gmail/
```

Click:

```text
Connect Gmail
```

Complete the Google authentication process.

A `token.json` file will be generated automatically.

---

## ⚠️ Security

Never upload the following files to GitHub:

```text
credentials.json
token.json
```

They are excluded through `.gitignore`.

Never publish OAuth client secrets or authentication tokens publicly.

---

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/DanishSolkar-30/Web-Gmail-Spam-API-NaiveBayes.git
```

### 2. Open the Project

```bash
cd Web-Gmail-Spam-API-NaiveBayes
```

### 3. Create a Virtual Environment

Windows:

```bash
python -m venv venv
```

### 4. Activate the Environment

PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Train the Model

```bash
python train_model.py
```

This creates:

```text
model/
├── model.pkl
└── vectorizer.pkl
```

### 7. Apply Django Migrations

```bash
python manage.py migrate
```

### 8. Start the Development Server

```bash
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000/
```

---

## 🖥️ Application Pages

### Dashboard

Provides an overview of the spam detection system and navigation to the two detection workflows.

### Manual Check

Allows users to paste an email and classify it without connecting Gmail.

### Gmail Inbox

Allows users to authenticate with Gmail and automatically classify recent inbox messages.

---

## 🧪 Sample Inputs

### Spam Example

```text
Congratulations! You have won $1,000 cash prize! Click now to claim your reward. This offer expires today!
```

Expected classification:

```text
Spam
```

### Not Spam Example

```text
Hello,

This is a reminder about our project meeting tomorrow at 10 AM. Please bring your project report.

Regards,
Mentor
```

Expected classification:

```text
Not Spam
```

---

## 📌 Important Files

| File                   | Purpose                                    |
| ---------------------- | ------------------------------------------ |
| `train_model.py`       | Trains and evaluates the Naive Bayes model |
| `model/model.pkl`      | Saved trained classifier                   |
| `model/vectorizer.pkl` | Saved CountVectorizer                      |
| `detector/views.py`    | Django application logic                   |
| `detector/urls.py`     | Application URL routing                    |
| `dashboard.html`       | Dashboard interface                        |
| `manual.html`          | Manual email classification interface      |
| `gmail.html`           | Gmail inbox interface                      |
| `script.js`            | Manual prediction interaction              |
| `style.css`            | Application styling                        |
| `credentials.json`     | Gmail OAuth credentials — private          |
| `token.json`           | Gmail authentication token — private       |

---

## 🎓 This Project Helped Me Understand

* Natural Language Processing
* Text classification
* Multinomial Naive Bayes
* CountVectorizer
* Train/test splitting
* Model evaluation
* Confusion matrices
* Precision, recall and F1-score
* Model serialization
* Django project structure
* Django URL routing
* Django views
* HTML/CSS/JavaScript integration
* AJAX-style prediction requests
* Gmail API integration
* Google OAuth 2.0 authentication
* API-based email retrieval
* Secure handling of API credentials
* Connecting machine learning models with web applications

---

## 🔮 Future Improvements

* Add email search and filtering.
* Add pagination for Gmail messages.
* Add spam probability visualization.
* Add downloadable prediction reports.
* Add database-based prediction history.
* Add user authentication.
* Add support for HTML email parsing.
* Add advanced NLP preprocessing.
* Experiment with TF-IDF and other classifiers.
* Deploy the application to a cloud platform.

---

## 👨‍💻 Author

**Danish Altaf Solkar**

Computer Department

Machine Learning & Web Development Project

---

## ⭐ Project

If you found this project useful or interesting, consider giving the repository a ⭐ on GitHub.


```

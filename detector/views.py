import os
import base64
import re
import pickle

from django.shortcuts import render, redirect
from django.http import JsonResponse

from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build


# ==========================================================
# PATH CONFIGURATION
# ==========================================================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)


MODEL_PATH = os.path.join(
    BASE_DIR,
    "model",
    "model.pkl"
)


VECTORIZER_PATH = os.path.join(
    BASE_DIR,
    "model",
    "vectorizer.pkl"
)


CREDENTIALS_PATH = os.path.join(
    BASE_DIR,
    "credentials.json"
)


TOKEN_PATH = os.path.join(
    BASE_DIR,
    "token.json"
)


# ==========================================================
# GMAIL API CONFIGURATION
# ==========================================================

SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly"
]


# ==========================================================
# LOAD MACHINE LEARNING MODEL
# ==========================================================

try:

    with open(
        MODEL_PATH,
        "rb"
    ) as model_file:

        model = pickle.load(
            model_file
        )


    with open(
        VECTORIZER_PATH,
        "rb"
    ) as vectorizer_file:

        vectorizer = pickle.load(
            vectorizer_file
        )


    MODEL_LOADED = True

    MODEL_ERROR = None


except Exception as e:

    model = None

    vectorizer = None

    MODEL_LOADED = False

    MODEL_ERROR = str(e)


# ==========================================================
# PREDICTION STATISTICS
# ==========================================================

prediction_history = []


# ==========================================================
# TEXT CLEANING
# ==========================================================

def clean_text(text):

    if not text:
        return ""

    text = str(text)

    text = text.lower()

    text = re.sub(
        r"http\S+|www\S+|https\S+",
        " URL ",
        text
    )

    text = re.sub(
        r"\S+@\S+",
        " EMAIL ",
        text
    )

    text = re.sub(
        r"\d+",
        " NUMBER ",
        text
    )

    text = re.sub(
        r"[^a-zA-Z\s]",
        " ",
        text
    )

    text = re.sub(
        r"\s+",
        " ",
        text
    )

    return text.strip()


# ==========================================================
# COMMON ML PREDICTION FUNCTION
# ==========================================================

def classify_email(text):

    if not MODEL_LOADED:

        return {
            "prediction": "Error",
            "confidence": 0,
            "message": (
                "Machine learning model could not "
                "be loaded."
            )
        }


    try:

        cleaned_text = clean_text(
            text
        )


        transformed_text = vectorizer.transform(
            [cleaned_text]
        )


        prediction = model.predict(
            transformed_text
        )[0]


        prediction_string = str(
            prediction
        ).lower()


        # ----------------------------------------------
        # Convert model output into readable label
        # ----------------------------------------------

        if prediction_string in [
            "spam",
            "1",
            "true",
            "yes"
        ]:

            result = "Spam"


        elif prediction_string in [
            "ham",
            "not spam",
            "not_spam",
            "0",
            "false",
            "no"
        ]:

            result = "Not Spam"


        else:

            result = str(
                prediction
            )


        # ----------------------------------------------
        # Confidence
        # ----------------------------------------------

        confidence = None


        if hasattr(
            model,
            "predict_proba"
        ):

            probabilities = model.predict_proba(
                transformed_text
            )[0]


            confidence = round(
                max(probabilities) * 100,
                2
            )


        return {
            "prediction": result,
            "confidence": confidence,
            "message": (
                "Prediction completed successfully."
            )
        }


    except Exception as e:

        return {
            "prediction": "Error",
            "confidence": 0,
            "message": str(e)
        }


# ==========================================================
# DASHBOARD
# ==========================================================

def dashboard(request):

    total = len(
        prediction_history
    )


    spam_count = prediction_history.count(
        "Spam"
    )


    ham_count = prediction_history.count(
        "Not Spam"
    )


    if total > 0:

        spam_percentage = round(
            (spam_count / total) * 100,
            2
        )


        ham_percentage = round(
            (ham_count / total) * 100,
            2
        )

    else:

        spam_percentage = 0

        ham_percentage = 0


    context = {

        "total": total,

        "spam_count": spam_count,

        "ham_count": ham_count,

        "spam_percentage": spam_percentage,

        "ham_percentage": ham_percentage,

        "model_loaded": MODEL_LOADED,

        "model_error": MODEL_ERROR,

    }


    return render(
        request,
        "detector/dashboard.html",
        context
    )


# ==========================================================
# MANUAL CHECK PAGE
# ==========================================================

def manual_check(request):

    context = {

        "model_loaded": MODEL_LOADED,

        "model_error": MODEL_ERROR,

    }


    return render(
        request,
        "detector/manual.html",
        context
    )


# ==========================================================
# MANUAL EMAIL PREDICTION
# ==========================================================

def predict_email(request):

    if request.method != "POST":

        return JsonResponse(
            {
                "success": False,
                "message": (
                    "Invalid request method."
                )
            },
            status=400
        )


    email_text = request.POST.get(
        "email_text",
        ""
    ).strip()


    if not email_text:

        return JsonResponse(
            {
                "success": False,
                "message": (
                    "Please enter an email."
                )
            },
            status=400
        )


    result = classify_email(
        email_text
    )


    if result["prediction"] == "Error":

        return JsonResponse(
            {
                "success": False,
                "message": result["message"]
            },
            status=500
        )


    # Store only manual predictions
    prediction_history.append(
        result["prediction"]
    )


    return JsonResponse(
        {
            "success": True,

            "prediction":
                result["prediction"],

            "confidence":
                result["confidence"],

            "message":
                result["message"],
        }
    )


# ==========================================================
# GMAIL AUTHENTICATION
# ==========================================================

def gmail_authenticate(request):

    creds = None


    # ------------------------------------------------------
    # Load existing token
    # ------------------------------------------------------

    if os.path.exists(
        TOKEN_PATH
    ):

        try:

            creds = Credentials.from_authorized_user_file(
                TOKEN_PATH,
                SCOPES
            )

        except Exception:

            creds = None


    # ------------------------------------------------------
    # Refresh expired token
    # ------------------------------------------------------

    if (
        creds
        and creds.expired
        and creds.refresh_token
    ):

        try:

            creds.refresh(
                Request()
            )

        except Exception:

            creds = None


    # ------------------------------------------------------
    # New authentication
    # ------------------------------------------------------

    if (
        not creds
        or not creds.valid
    ):

        if not os.path.exists(
            CREDENTIALS_PATH
        ):

            return render(
                request,
                "detector/gmail.html",
                {
                    "error": (
                        "credentials.json was not found. "
                        "Place your Gmail API credentials.json "
                        "in the project root."
                    ),

                    "model_loaded":
                        MODEL_LOADED,
                }
            )


        flow = InstalledAppFlow.from_client_secrets_file(
            CREDENTIALS_PATH,
            SCOPES
        )


        creds = flow.run_local_server(
            port=0
        )


        with open(
            TOKEN_PATH,
            "w"
        ) as token:

            token.write(
                creds.to_json()
            )


    return redirect(
        "gmail_emails"
    )


# ==========================================================
# GMAIL INBOX
# ==========================================================

def gmail_emails(request):

    creds = None


    # ------------------------------------------------------
    # Load Gmail token
    # ------------------------------------------------------

    if os.path.exists(
        TOKEN_PATH
    ):

        try:

            creds = Credentials.from_authorized_user_file(
                TOKEN_PATH,
                SCOPES
            )

        except Exception:

            creds = None


    # ------------------------------------------------------
    # Authenticate if necessary
    # ------------------------------------------------------

    if (
        not creds
        or not creds.valid
    ):

        return render(
            request,
            "detector/gmail.html",
            {
                "model_loaded":
                    MODEL_LOADED,

                "needs_auth":
                    True,
            }
        )


    try:

        service = build(
            "gmail",
            "v1",
            credentials=creds
        )


        # --------------------------------------------------
        # Retrieve inbox
        # --------------------------------------------------

        response = service.users().messages().list(

            userId="me",

            labelIds=[
                "INBOX"
            ],

            maxResults=20

        ).execute()


        messages = response.get(
            "messages",
            []
        )


        email_results = []


        spam_count = 0

        ham_count = 0


        # --------------------------------------------------
        # Process emails
        # --------------------------------------------------

        for message in messages:

            message_id = message["id"]


            email_data = service.users().messages().get(

                userId="me",

                id=message_id,

                format="full"

            ).execute()


            payload = email_data.get(
                "payload",
                {}
            )


            headers = payload.get(
                "headers",
                []
            )


            sender = ""

            subject = ""


            for header in headers:

                name = header.get(
                    "name",
                    ""
                ).lower()


                value = header.get(
                    "value",
                    ""
                )


                if name == "from":

                    sender = value


                elif name == "subject":

                    subject = value


            body = extract_email_body(
                payload
            )


            combined_text = (
                subject
                + " "
                + body
            )


            result = classify_email(
                combined_text
            )


            prediction = result[
                "prediction"
            ]


            if prediction == "Spam":

                spam_count += 1


            elif prediction == "Not Spam":

                ham_count += 1


            email_results.append(
                {
                    "sender":
                        sender,

                    "subject":
                        subject
                        if subject
                        else "(No Subject)",

                    "body":
                        body[:500],

                    "prediction":
                        prediction,

                    "confidence":
                        result[
                            "confidence"
                        ],
                }
            )


        total = len(
            email_results
        )


        if total > 0:

            spam_percentage = round(
                (spam_count / total) * 100,
                2
            )


            ham_percentage = round(
                (ham_count / total) * 100,
                2
            )

        else:

            spam_percentage = 0

            ham_percentage = 0


        context = {

            "emails":
                email_results,

            "total":
                total,

            "spam_count":
                spam_count,

            "ham_count":
                ham_count,

            "spam_percentage":
                spam_percentage,

            "ham_percentage":
                ham_percentage,

            "gmail_connected":
                True,

            "model_loaded":
                MODEL_LOADED,

        }


        return render(
            request,
            "detector/gmail.html",
            context
        )


    except Exception as e:

        return render(
            request,
            "detector/gmail.html",
            {
                "error":
                    str(e),

                "model_loaded":
                    MODEL_LOADED,

                "gmail_connected":
                    False,
            }
        )


# ==========================================================
# EXTRACT GMAIL BODY
# ==========================================================

def extract_email_body(payload):

    body = ""


    # ------------------------------------------------------
    # Single-part email
    # ------------------------------------------------------

    if "body" in payload:

        data = payload[
            "body"
        ].get(
            "data"
        )


        if data:

            try:

                body = base64.urlsafe_b64decode(
                    data
                ).decode(
                    "utf-8",
                    errors="ignore"
                )

            except Exception:

                body = ""


    # ------------------------------------------------------
    # Multipart email
    # ------------------------------------------------------

    parts = payload.get(
        "parts",
        []
    )


    for part in parts:

        mime_type = part.get(
            "mimeType",
            ""
        )


        if mime_type == "text/plain":

            data = part.get(
                "body",
                {}
            ).get(
                "data"
            )


            if data:

                try:

                    body += base64.urlsafe_b64decode(
                        data
                    ).decode(
                        "utf-8",
                        errors="ignore"
                    )

                except Exception:

                    pass


        elif "parts" in part:

            body += extract_email_body(
                part
            )


    return body.strip()

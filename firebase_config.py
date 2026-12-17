import os
import firebase_admin
from firebase_admin import credentials, db
from dotenv import load_dotenv

load_dotenv()

cred = credentials.Certificate("firebase_credentials.json")

firebase_admin.initialize_app(cred, {
    "databaseURL": os.environ["FIREBASE_DATABASE_URL"]
})

firebase_ref = db.reference("/pill_dispenser")
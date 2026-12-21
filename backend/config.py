<<<<<<< HEAD
# backend/config.py

import os
from dotenv import load_dotenv

load_dotenv()

class Config:
=======
# backend/config.py

import os
from dotenv import load_dotenv

load_dotenv()

class Config:
>>>>>>> cab66271f41ffd41f9bc00ff9da8df226744524b
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
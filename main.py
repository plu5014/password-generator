from fastapi import FastAPI
import random
import string

app = FastAPI()

@app.get("/generate-password")
def generate_password(length: int = 12):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for i in range(length))
    return {"password" : password}
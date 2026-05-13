from fastapi import FastAPI
from fastapi.responses import FileResponse
import random
import string

app = FastAPI()

@app.get("/")
def read_index():
    return FileResponse("index.html")

@app.get("/generate-password")
def generate_password(
    length: int = 12,
    include_numbers: bool = True,
    include_symbols: bool = True,
    include_uppercase: bool = True
):
    characters = string.ascii_lowercase
    
    if include_uppercase:
        characters += string.ascii_uppercase
    if include_numbers:
        characters += string.digits
    if include_symbols:
        characters += string.punctuation
    
    password = ''.join(random.choice(characters) for i in range(length))
    return {"password": password}
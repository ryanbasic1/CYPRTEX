def encrypet(string , password):
    movement = 0
    for i in password:
        movement += ord(i)
    answer = []
    for i in string:
        print(ord(i))
        answer.append(ord(i)+movement)
    return answer

def decrypt(answer,password):
    movement = 0
    for i in password:
        movement += ord(i)
    strings  = ""
    for j in answer:
        value = j-movement
        if value < 0 or value > 0x10FFFF:
            return "Invalid password"
        else:
            strings += chr(value)
    return strings


from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware



app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://cyprtex-1.onrender.com"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
async def root():
    return {"message": "API is working fine"}
@app.post("/send_encryption/{text}/{password}")
async def encryptiondata(text:str,password:str):
    return f"encrypted data succesfully := {encrypet(text,password)}"

@app.post('/decryption/{text}/{password}')
async def decryptiondata(text:str,password:str):
    text = text.replace("[","").replace("]","")
    numbers = [int(i) for i in text.split(",")]
    return f"decrypted data succesfully := {decrypt(numbers,password)}"
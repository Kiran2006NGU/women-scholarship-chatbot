from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from data import scholarship_data

app = FastAPI()

# Allow frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class UserQuery(BaseModel):
    message: str

@app.get("/")
def home():
    return {"message": "Women Scholarship Chatbot is Running 🚀"}

@app.post("/chat")
def chat(query: UserQuery):
    user_message = query.message.lower()
    
    for key in scholarship_data:
        if key in user_message:
            return {"response": scholarship_data[key]}
    
    return {
        "response": "Sorry, I don't have information about that. Please ask about scholarships or women schemes in India."
    }
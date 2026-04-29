from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
from datetime import datetime

app = FastAPI(
    title="Simple Chatbot Backend",
    description="FastAPI-based chatbot backend using REST API concepts",
    version="1.0.0"
)

# -----------------------------
# Request and Response Models
# -----------------------------

class ChatRequest(BaseModel):
    user_id: str
    message: str


class ChatResponse(BaseModel):
    user_id: str
    user_message: str
    bot_response: str
    timestamp: str


class ChatHistory(BaseModel):
    user_id: str
    user_message: str
    bot_response: str
    timestamp: str


# -----------------------------
# In-memory Database (Demo)
# -----------------------------

chat_db: List[dict] = []


# -----------------------------
# Helper Function
# -----------------------------

def generate_bot_response(message: str) -> str:
    """
    Simple chatbot response logic.
    Replace this with AI/ML model integration if needed.
    """

    message = message.lower()

    if "hello" in message or "hi" in message:
        return "Hello! How can I help you today?"

    elif "how are you" in message:
        return "I'm doing great! Thanks for asking."

    elif "your name" in message:
        return "I am your FastAPI Chatbot Assistant."

    elif "bye" in message:
        return "Goodbye! Have a great day."

    else:
        return "Sorry, I am still learning. Please ask something else."


# -----------------------------
# API Endpoints
# -----------------------------

@app.get("/")
def home():
    return {
        "message": "Welcome to FastAPI Chatbot Backend",
        "status": "Running Successfully"
    }


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    """
    Main chatbot interaction endpoint
    """

    bot_reply = generate_bot_response(request.message)
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    chat_entry = {
        "user_id": request.user_id,
        "user_message": request.message,
        "bot_response": bot_reply,
        "timestamp": current_time
    }

    chat_db.append(chat_entry)

    return ChatResponse(**chat_entry)


@app.get("/history/{user_id}", response_model=List[ChatHistory])
def get_chat_history(user_id: str):
    """
    Fetch chat history for a specific user
    """

    history = [chat for chat in chat_db if chat["user_id"] == user_id]

    if not history:
        raise HTTPException(
            status_code=404,
            detail="No chat history found for this user"
        )

    return history


@app.delete("/history/{user_id}")
def delete_chat_history(user_id: str):
    """
    Delete chat history for a specific user
    """

    global chat_db

    existing_records = len(chat_db)
    chat_db = [chat for chat in chat_db if chat["user_id"] != user_id]

    if len(chat_db) == existing_records:
        raise HTTPException(
            status_code=404,
            detail="No records found to delete"
        )

    return {
        "message": f"Chat history deleted successfully for user: {user_id}"
    }


# -----------------------------
# Run the Application
# -----------------------------

# Run using:
# uvicorn main:app --reload

# Example API Testing:
# POST /chat
# {
#   "user_id": "samson123",
#   "message": "Hello"
# }

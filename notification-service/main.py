from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

app = FastAPI(title="Notification Service")


class NotificationRequest(BaseModel):
    user_id: int
    order_id: int
    message: Optional[str] = None


class NotificationResponse(BaseModel):
    notification_id: int
    user_id: int
    message: str
    status: str


notifications_db = {}
next_id = 1


@app.get("/")
def root():
    return {"service": "Notification Service", "status": "running"}


@app.post("/send", response_model=NotificationResponse)
def send_notification(notification: NotificationRequest):
    global next_id
    msg = notification.message or f"Уведомление о заказе #{notification.order_id}"
    new_notification = {
        "notification_id": next_id,
        "user_id": notification.user_id,
        "message": msg,
        "status": "sent",
    }
    notifications_db[next_id] = new_notification
    next_id += 1
    return new_notification


@app.get("/notifications/{user_id}")
def get_user_notifications(user_id: int):
    result = [n for n in notifications_db.values() if n["user_id"] == user_id]
    return result

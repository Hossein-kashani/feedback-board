from pydantic import BaseModel


class FeedbackCreate(BaseModel):
    title: str
    message: str
    
class StatusUpdate(BaseModel):
    status: str
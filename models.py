from sqlalchemy import Column, Integer, String, Text
from database import Base

class Feedback(Base):
    __tablename__ = "feedbacks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    message = Column(Text)
    status = Column(String, default="registered")
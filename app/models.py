from pydantic import BaseModel


class PostOutput(BaseModel):
    bot_id: str
    topic: str
    post_content: str

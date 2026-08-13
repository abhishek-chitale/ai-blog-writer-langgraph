import operator
from typing import Annotated, TypedDict
from app.models.schemas import Plan

class ChatState(TypedDict, total=False):
    topic: str
    plan: Plan
    sections: Annotated[list[dict], operator.add]
    final: str

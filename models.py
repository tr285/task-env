from pydantic import BaseModel
from typing import List

class Observation(BaseModel):
    agent_pos: List[int]
    goal_pos: List[int]
    grid_size: int
    steps: int

    def model_dump(self):
        return self.dict()

class Action(BaseModel):
    move: str
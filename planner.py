import os
from enum import Enum
from pydantic import BaseModel, Field

from dotenv import load_dotenv
from google import genai

#Load secret settings from .env
load_dotenv()

#Define task statuses
class TaskStatus(str, Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"

#Task model
class Task(BaseModel):
    id: int = Field(gt=0)
    description: str = Field(min_length=3)
    status: TaskStatus = TaskStatus.PENDING

#WorkflowPlan model
class WorkflowPlan(BaseModel):
    goal: str = Field(min_length=5)
    tasks: list[Task] = Field(min_length=1)

class TaskSuggestions(BaseModel):
    tasks: list[str] = Field(min_length=1)

#Planner class
class Planner:
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("Gemini API key is missing. Check your .env file.")
        self.client = genai.Client(api_key=api_key)

        self.model = os.getenv(
            "GEMINI_MODEL",
            "gemini-3.8-flash"
        )

    #Our original mannual planner
    def create_plan(self, goal: str, task_descriptions: list[str]) -> WorkflowPlan:
        goal = goal.strip()
        if not goal:
            raise ValueError("Goal cannot be empty.")
        if not task_descriptions:
            raise ValueError("At least one task is required.")

        tasks = []
        for index, description in enumerate(task_descriptions, start=1):
            task = Task(
                id=index,
                description=description.strip()
            )
            tasks.append(task)

        return WorkflowPlan(
            goal=goal,
            tasks=tasks
        )

#New AI-powered planner
    def create_plan_from_goal(self, goal: str) -> WorkflowPlan:
        goal = goal.strip()
        if not goal:
            raise ValueError("Please enter a goal.")

        prompt = f"""You are an Ai workflow planning assistant.
        Break the user's goal into clear, practical, small steps that can be completed one by one.
        Avoid vague tasks.
        User's goal: {goal}"""

        #Send the goal to Gemini
        response = self.client.interactions.create(
            model = self.model,
            input = prompt,
            response_format={
                "type": "text",
                "mime_type": "application/json",
                "schema": TaskSuggestions.model_json_schema()
            }
        )

        #Convert Gemini's response into our pydantic model
        suggestions = TaskSuggestions.model_validate_json(
            response.output_text
        )

        #Our pyton code assigns IDs and task statuses
        return self.create_plan(
            goal, 
            suggestions.tasks
        )

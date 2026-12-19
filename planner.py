from enum import Enum
from pydantic import BaseModel, Field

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

#Planner class
class Planner:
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

        plan = WorkflowPlan(
            goal=goal,
            tasks=tasks
        )

        return plan
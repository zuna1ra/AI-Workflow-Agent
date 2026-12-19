from planner import Planner

planner = Planner()
goal = "Research three AI automation tools and compare them."

task_descriptions = [
    "Find three AI automation tools",
    "Collect their main features",
    "Compare their features",
    "Prepare a comparison report"
]

plan = planner.create_plan(goal, task_descriptions)

print(plan.model_dump_json(indent=2))
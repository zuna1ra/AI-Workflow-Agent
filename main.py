from planner import Planner

def main():
    print("\nAI WORKFLOW AGENT")
    print("-------------------")
    try:
        #create our planner
        planner = Planner()
        #Ask the user for a goal
        goal = input("\nWhat do you want to accomplish? \n>")

        print("Gemini is creating your workflow...\n")

        #Ask gemini to break the goal into tasks
        plan = planner.create_plan_from_goal(goal)

        #Display the result
        print("YOUR WORKFLOW PLAN")
        print("==================")

        print(plan.model_dump_json(indent=2))

    except ValueError as error:
        print(f"\nError: {error}") 

    except Exception as error:
        print("\nSomething went wrong:")
        print(error)
if __name__ == '__main__':
    main()

    

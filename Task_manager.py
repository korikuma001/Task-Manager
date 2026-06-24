import json
tasks = []
#-----------------------------------------------------------------------------------------------------------
def load_file():
        global tasks
        try:
                with open("tasks.txt", "r") as f:
                        tasks = json.load(f)
        except:
                tasks = []
#------------------------------------------------------------------------------------------------------        
def save_tasks():
        with open("tasks.txt", "w") as f:
                json.dump(tasks, f)
#-------------------------------------------------------------------------------------------------------------
                
def add_tasks():
        n = int(input("Enter how many Task you gonna fill between(1-10):-"))
        if n in range(10):
                for i in range(n) :
                        Tadding = input("Enter Desire Tasks:-")
                        tasks.append({"task": Tadding, "done": False})
                save_tasks()
        else:
                print("For adding Task, they should be in range of 1 - 10")
                print("")
#-------------------------------------------------------------------------------------------------------------                
def view_tasks():
        if not tasks:
                print("No tasks")
        else:
                for i, t in enumerate(tasks, 1):
                        status = "✓" if t["done"] else " "
                        print(f"{i}, {t['task']}, [{status}]")
        print("")
#------------------------------------------------------------------------------------------------------

def delete_tasks():
        if not tasks:
                print("No tasks to delete")
        else:
                for i, t in enumerate(tasks, 1):
                        print(i, t)
                num = int(input("Enter task number:"))
                tasks.pop(num - 1)
                save_tasks()
        print("")

#-----------------------------------------------------------------------------------------------------
def menu():
        print("1. Add Task")
        print("2. View Task")
        print("3. Delete Task")
        print("4. Mark as Done")
        print("5. Exit")
        return input("Enter Choice:-")
        print("")
        
#------------------------------------------------------------------------------------------------------
def mark_done():
        if not tasks:
                print("No tasks")
                return

        view_tasks()

        num = int(input("Enter task number:")
        tasks[num - 1]["done"] = True
        save_tasks()
                

#------------------------------------------------------------------------------------------------------
load_file()
        
while True:
        choice = menu()
        
        if choice == "1":
                add_tasks()

        elif choice == "2":
                view_tasks()
        
        elif choice == "3":
                delete_tasks()
        elif choice == "4":
                mark_done()
        elif choice == "5":
               break
        else:
                print("Invalid choice")
                print("")

        
        



print(tick)
















                


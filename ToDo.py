class Task:
  def __init__(self, name, status):
    self.name = name
    self.status = status    

task1 = Task("Learn DS", True)
task2 = Task("Learn ML", False)
task3 = Task("Learn AI", False)

toDoList = {
    "1": task1, 
    "2": task2, 
    "3": task3
}

def Run(toDoList):
    run = True
    while(run):
        print("")
        print("===== To Do List =====")
        print("1. Add Task")
        print("2. Show Tasks")
        print("3. Mark Task as Done")
        print("4. Exit")
        input_choice = int(input("Enter your choice: "))
        print("")
        
        match input_choice:
            case 1:
                task_name = input("Task name to add: ")
                tasksKeysList = list(toDoList.keys())
                tasksKeysListSorted = tasksKeysList.sort()
                print(tasksKeysListSorted) # not sure why it's coming as None
                lastTaskNum = tasksKeysListSorted[len(tasksKeysListSorted) - 1]
                #print(lastTaskNum)
                toDoList[str(lastTaskNum + 1)] = Task(task_name, False)
                toDoList.add(Task(task_name, False))
            case 2:
                print("Tasks:")
                for task in toDoList:
                    #print(task)
                    print(f'{task}. {toDoList[task].name} - {toDoList[task].status}')
            case 3:
                task_number = int(input("Enter the task number to mark as done: "))
                #toDoList.add(Task(task_name, False))
            case 4:
                run = False
            case _:
                print("Incorrect entry")
        
Run(toDoList)
print("Exiting the program")
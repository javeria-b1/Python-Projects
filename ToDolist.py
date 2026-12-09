#                                        TO_DO LIST


name = input("Enter your name: ")
project_name = "Calculator"

print("Hello",name,"Welcome to",project_name.title())

tasks=[]

while True:
    print("\n---choice manager---")
    print("1. Add a task")
    print("2. Search a task")
    print("3. Remove a task")
    print("4. View all tasks")
    print("5. Exit")

    choice=input("enter a task(1-5)")

#add a task
    if choice ==1:
        task = input("enter task:")
        if task in tasks:
            print("task already exists")
        else:
            tasks.append(task)
            print("task added sucessfully")


 #to search for a task
    elif choice ==2:
        task = input("enter a task: ")
        if task in tasks:
            print(task in tasks)
        else:
            print("task not found")


 # to remove a task   
    elif choice ==3:
        if task in tasks:
            del tasks [task]
            print("task deleted sucessfully")
        else:
            print("task not found")

 # to view all tasks
    elif choice ==4:
        if len(tasks) ==0:
            print("no task avaliable ")
        else:
            print("choice list")
            print(tasks)

 # to exit
    elif choice ==5:
        print("exiting choice manager, good bye")
        break
    else:
        print("invalid. enter a valid choice (1-5)")
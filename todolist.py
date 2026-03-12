List = []

def main():
    while True:

        print("1. Add Task")
        print("2. Remove Task")
        print("3. Task Completed")
        print("4. Exit")
        choice = input("Enter the operation no. (1-4):")

        if choice == "1":
            n = int(input("Enter no. of Tasks To add:"))
            for i in range(n):
                enter_task = input("Enter the task :")
                List.append(enter_task)
            print(List)
            print("Task Added successfully")

        elif choice == "2":
            m = int(input("Enter no. of Tasks to remove:"))
            for i in range(m):
                enter_task2 = input("Enter the task to Remove:")
                List.remove(enter_task2)
            print(List)   
            print("Task Remove successfully")

        elif choice == "3":
            print(List)

        elif choice == "4":
            print("Thank you")
            break
main()       
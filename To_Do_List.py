import csv
from datetime import datetime

class Task:
    def __init__(self , name:str , description:str , priority:str , created_at: str = None):
        priorites = ["High","Medium","Low"]
        if priority not in priorites:
            raise ValueError(f"Priority must be one of {priorites}")
            
        self.name = name
        self.description = description
        self.priority = priority
        self.created_at = created_at if created_at else datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
    def __str__(self):
        return f"name :{self.name} | Description:{self.description} | Priority:{self.priority} | Created At: {self.created_at}"
    
class ToDoList:
    
    def __init__(self):
        self.tasks = []
        
    def add_task(self,task):
        self.tasks.append(task)
        
    def remove_task(self,task_name):
        for task in self.tasks:
            if task.name == task_name:
                self.tasks.remove(task)
                return True
        return False
        
    def view_task(self):
        if not self.tasks:
            print("No task found")
        else:
            for idx,task in enumerate(self.tasks,1):
                print(f"{idx}.{task}") 
            
    def save_to_csv(self,filename = "list.csv"):
        with open(filename, mode="w",newline="", encoding="utf-8") as file:
            writer = csv.writer(file) 
            writer.writerow(["name", "description", "priority", "created_at"])
            for task in self.tasks:
                writer.writerow([task.name, task.description, task.priority, task.created_at])
                
    def load_from_csv(self,filename = "list.csv"):
        try:
            
            with open(filename, mode="r",newline="", encoding="utf-8") as file:
                reader = csv.reader(file)
                next(reader)
                self.tasks = []
                for row in reader:
                    name, description, priority, created_at = row
                    self.tasks.append(Task(name, description, priority, created_at))
        except FileNotFoundError:
            print("creating new list... , file not find")
            
def main():
    todo_list = ToDoList()
    todo_list.load_from_csv()
        
    while True:
        print("\n Admin list") 
        print("1. Add new work")
        print("2. remove work")
        print("3. show list work")
        print("4. save and exit")
            
        choise = input("please enter the desired option:")
            
        if choise == "1" :
            name = input("name work: ")
            description = input("description: ")
            priority = input("priority (High , Medium, Low): ")
            todo_list.add_task(Task(name,description,priority))
            print("Task added successfully")
                
        elif choise == "2":
            todo_list.view_task()
            task_name = input("name work for delete: ")
            if todo_list.remove_task(task_name):
                print("Task removed successfully")
            else:
                print("Task not found!!!!")
                    
        elif choise == "3":
            print("\n--- Task List ---")
            todo_list.view_task()
                
        elif choise == "4":
            todo_list.save_to_csv()
            print(" All tasks saved.  by!")
            break
        else:
            print("Errrrorrr!!!!!!!")
                
if __name__ == "__main__":
     main()
                   
                             
                
    
    
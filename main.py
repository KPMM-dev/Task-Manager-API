from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def root():
    return {"message": "Task Manager API"}


@app.get("/hello")
def hello():
    return {"message": "Hello world"}


class Task:
    def __init__(self, id, title, completed=False):
        self.id = id
        self.title = title
        self.completed = completed

    def __str__(self):
        status = "Completed" if self.completed else "Not Completed"
        return f" - {self.id} - {self.title}  - {status}"

    def to_dict(self):
        return {"id": self.id, "title": self.title, "completed": self.completed}


class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self, title):
        task_id = len(self.tasks) + 1
        new_task = Task(task_id, title)
        self.tasks.append(new_task)
        print(f"Task '{title}' added successfully.")

    def list_tasks(self):
        if not self.tasks:
            return []
        return [task.to_dict() for task in self.tasks]


manager = TaskManager()


@app.get("/tasks")
def list_tasks():
    return manager.list_tasks()


@app.post("/tasks")
def add_task(title: str):
    manager.add_task(title)
    return {"message": f"Task '{title}' added successfully."}

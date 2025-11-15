from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# Modelo de dados
class Task(BaseModel):
    id: int
    titulo: str
    descricao: str = None
    concluida: bool = False

# "Banco de dados" em memória
db = []

# Criar tarefa (CREATE)
@app.post("/tasks")
def criar_tarefa(task: Task):
    # Verifica se o ID já existe
    if any(t.id == task.id for t in db):
        raise HTTPException(status_code=400, detail="ID já existe!")
    db.append(task)
    return task

@app.get("/")
def raiz():
    return {"msg": "API FastAPI está funcionando!"}


# Listar todas as tarefas (READ)
@app.get("/tasks")
def listar_tarefas():
    return db

# Obter tarefa por ID (READ)
@app.get("/tasks/{task_id}")
def obter_tarefa(task_id: int):
    for task in db:
        if task.id == task_id:
            return task
    raise HTTPException(status_code=404, detail="Tarefa não encontrada")

# Atualizar tarefa inteira (UPDATE)
@app.put("/tasks/{task_id}")
def atualizar_tarefa(task_id: int, updated_task: Task):
    for i, task in enumerate(db):
        if task.id == task_id:
            db[i] = updated_task
            return updated_task
    raise HTTPException(status_code=404, detail="Tarefa não encontrada")

# Deletar tarefa (DELETE)
@app.delete("/tasks/{task_id}")
def deletar_tarefa(task_id: int):
    for i, task in enumerate(db):
        if task.id == task_id:
            db.pop(i)
            return {"msg": "Tarefa deletada"}
    raise HTTPException(status_code=404, detail="Tarefa não encontrada")

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from uuid import uuid4

app = FastAPI(
    title="API de Controle de Inventário",
    description="API RESTful para gerenciamento de produtos em Cloud",
    version="1.0.0"
)

class Produto(BaseModel):
    id: Optional[str] = None
    nome: str
    descricao: str
    preco: float
    quantidade: int

banco_dados: List[Produto] = []

@app.get("/", tags=["Status"])
def home():
    return {"status": "online", "msg": "API de Inventário rodando com sucesso"}

@app.get("/produtos", response_model=List[Produto], tags=["Inventário"])
def listar_produtos():
    return banco_dados

@app.post("/produtos", response_model=Produto, status_code=201, tags=["Inventário"])
def criar_produto(produto: Produto):
    produto.id = str(uuid4())  # Gera ID único
    banco_dados.append(produto)
    return produto

@app.delete("/produtos/{produto_id}", tags=["Inventário"])
def deletar_produto(produto_id: str):
    for index, item in enumerate(banco_dados):
        if item.id == produto_id:
            banco_dados.pop(index)
            return {"msg": f"Produto {produto_id} removido com sucesso"}
    raise HTTPException(status_code=404, detail="Produto não encontrado")
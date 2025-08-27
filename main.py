from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List

app = FastAPI()

 
class Libro(BaseModel):
    id: int = Field(..., gt=0, description="ID único del libro, mayor que 0")
    titulo: str = Field(..., min_length=3, max_length=100, description="Título del libro")
    autor: str = Field(..., min_length=3, max_length=50, description="Autor del libro")
    anio: int = Field(..., ge=1500, le=2025, description="Año de publicación")

 
libros: List[Libro] = []

 
@app.post("/libros/", response_model=Libro, status_code=201)
async def crear_libro(libro: Libro):
    libros.append(libro)
    return libro


@app.get("/libros/", response_model=List[Libro])
async def listar_libros():
    return libros


@app.put("/libros/{libro_id}", response_model=Libro)
async def actualizar_libro(libro_id: int, libro: Libro):
    for i, l in enumerate(libros):
        if l.id == libro_id:
            libros[i] = libro
            return libro
    raise HTTPException(status_code=404, detail="Libro no encontrado")


@app.delete("/libros/{libro_id}", status_code=204)
async def eliminar_libro(libro_id: int):
    for i, l in enumerate(libros):
        if l.id == libro_id:
            del libros[i]
            return
    raise HTTPException(status_code=404, detail="Libro no encontrado")

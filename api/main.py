from fastapi import FastAPI
from sqlalchemy.orm import Session

from database import engine, SessionLocal
from models import Base, Alumno

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def inicio():
    return {"mensaje": "API funcionando"}

@app.get("/alumnos")
def obtener_alumnos():

    db: Session = SessionLocal()

    alumnos = db.query(Alumno).all()

    resultado = []

    for alumno in alumnos:
        resultado.append({
            "id": alumno.id,
            "nombre": alumno.nombre,
            "carrera": alumno.carrera,
            "semestre": alumno.semestre
        })

    db.close()

    return resultado


@app.post("/alumnos")
def crear_alumno(datos: dict):

    db: Session = SessionLocal()

    nuevo = Alumno(
        nombre=datos["nombre"],
        carrera=datos["carrera"],
        semestre=datos["semestre"]
    )

    db.add(nuevo)
    db.commit()

    db.close()

    return {"mensaje": "Alumno agregado"}


@app.get("/alumnos/{id}")
def obtener_alumno(id: int):

    db: Session = SessionLocal()

    alumno = db.query(Alumno).filter(Alumno.id == id).first()

    db.close()

    if alumno:
        return {
            "id": alumno.id,
            "nombre": alumno.nombre,
            "carrera": alumno.carrera,
            "semestre": alumno.semestre
        }

    return {"mensaje": "No encontrado"}


@app.delete("/alumnos/{id}")
def eliminar_alumno(id: int):

    db: Session = SessionLocal()

    alumno = db.query(Alumno).filter(Alumno.id == id).first()

    if alumno:
        db.delete(alumno)
        db.commit()

    db.close()

    return {"mensaje": "Alumno eliminado"}
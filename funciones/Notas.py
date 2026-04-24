import threading
import time
import random

from funciones.Gimnasio import MiSemaforo

def Notas(Estudiantes=4, Profesores=2):    
    cant_lectores = 0
    mutex_lectores = threading.Lock()
    sem_escritor = MiSemaforo(1) 
    estados = []

    def estudiante_lector(id_lector):
        nonlocal cant_lectores
        
        with mutex_lectores:
            cant_lectores += 1
            if cant_lectores == 1:
                sem_escritor.esperar()
                
        estados.append(f"Estudiante {id_lector} está LEYENDO las notas")
        time.sleep(random.uniform(0.2, 0.5))
        estados.append(f"Estudiante {id_lector} terminó de leer")
        
        with mutex_lectores:
            cant_lectores -= 1
            if cant_lectores == 0:
                sem_escritor.senial()

    def profesor_escritor(id_escritor):
        estados.append(f"Profesor {id_escritor} esperando para escribir")
        sem_escritor.esperar()
        
        estados.append(f"Profesor {id_escritor} ESTÁ ESCRIBIENDO EN EL TABLÓN")
        time.sleep(random.uniform(0.5, 1.0))
        estados.append(f"Profesor {id_escritor} terminó de escribir")
        
        sem_escritor.senial()

    hilos = []
    for i in range(Estudiantes): hilos.append(threading.Thread(target=estudiante_lector, args=(i+1,)))
    for i in range(Profesores): hilos.append(threading.Thread(target=profesor_escritor, args=(i+1,)))

    random.shuffle(hilos)
    
    for h in hilos:
        h.start()
        time.sleep(0.1)

    for h in hilos:
        h.join()

    return estados

if __name__ == "__main__":
    resultados = Notas(5,5)
    for resultado in resultados:
        print(resultado)
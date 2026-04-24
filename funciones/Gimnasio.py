import threading
import time
import random

class MiSemaforo:
    def __init__(self, valor):
        self.contador = valor
        self.cerrojo = threading.Lock()
        self.cola_espera = threading.Condition(self.cerrojo) 

    def esperar(self):
        with self.cola_espera: 
            while self.contador == 0:
                self.cola_espera.wait() 
            
            self.contador -= 1

    def senial(self):
        with self.cola_espera:
            self.contador += 1
            
            self.cola_espera.notify() 

def Gimnasio(n_atletas=8):
    semaforo_gimnasio = MiSemaforo(3)
    estados=[]

    def atleta(id_atleta):
        estados.append(f"Atleta {id_atleta} esperando para entrar al gimnasio")
        semaforo_gimnasio.esperar()
        estados.append(f"Atleta {id_atleta} ha entrado al gimnasio. Atletas dentro: {3 - semaforo_gimnasio.contador}")
        time.sleep(random.uniform(0.5, 2.0))
        estados.append(f"Atleta {id_atleta} ha salido del gimnasio. Atletas dentro: {3 - semaforo_gimnasio.contador}")
        semaforo_gimnasio.senial()

    hilos_atletas = []
    for i in range(n_atletas):
        hilo = threading.Thread(target=atleta, args=(i+1,))
        hilos_atletas.append(hilo)
        hilo.start()

    for hilo in hilos_atletas:
        hilo.join()
    
    return estados

def main():
    resultados = Gimnasio()
    for resultado in resultados:
        print(resultado)

if __name__ == "__main__":    main()
import threading
import time
import random

from funciones.Gimnasio import MiSemaforo

def Panaderia():  
    espacios_vacios = MiSemaforo(5)
    panes_listos = MiSemaforo(0)
    mutex_vitrina = threading.Lock()
    vitrina = []

    estados = []

    def panadero():
        for i in range(5):
            time.sleep(random.uniform(0.1, 0.3))
            pan = f"Pan #{i+1}"
            estados.append(f"Panadero preparando {pan}")

            espacios_vacios.esperar()
            with mutex_vitrina:
                vitrina.append(pan)
                estados.append(f"Panadero colocó {pan}. Panes en vitrina: {len(vitrina)}")
            panes_listos.senial()

    def cliente(id_cliente):
        for _ in range(1):
            time.sleep(random.uniform(0.2, 0.9))
            estados.append(f"Cliente {id_cliente} esperando pan")
            panes_listos.esperar()
            with mutex_vitrina:
                pan = vitrina.pop(0)
                estados.append(f"Cliente {id_cliente} compró {pan}. Panes en vitrina: {len(vitrina)}")
            espacios_vacios.senial()

    h_panadero = threading.Thread(target=panadero)
    h_clientes = [threading.Thread(target=cliente, args=(i+1,)) for i in range(5)]

    h_panadero.start()
    for c in h_clientes:
        c.start()

    h_panadero.join()
    for c in h_clientes:
        c.join()

    return estados

if __name__ == "__main__":
    resultados = Panaderia()
    for resultado in resultados:
        print(resultado)
import threading
import time
import random

def Barrera(procesos=5):    
    contador = 0
    N_TOTAL = procesos
    mtx_barrera = threading.Lock()
    var_cond_barrera = threading.Condition(mtx_barrera)
    estados = []

    def proceso_fase(id_hilo):
        nonlocal contador
        
        estados.append(f"Hilo {id_hilo} iniciando Fase 1")
        time.sleep(random.uniform(0.1, 1.0)) 
        
        with var_cond_barrera:
            contador += 1
            estados.append(f"Hilo {id_hilo} llegó a la barrera. Contador: {contador}/{N_TOTAL}")
            
            if contador == N_TOTAL:
                estados.append("\nÚLTIMO HILO LLEGo\n")
                var_cond_barrera.notify_all()
            else:
                while contador < N_TOTAL:
                    var_cond_barrera.wait()
        
        estados.append(f"Hilo {id_hilo} iniciando Fase 2")

    hilos = []
    for i in range(N_TOTAL):
        hilo = threading.Thread(target=proceso_fase, args=(i+1,))
        hilos.append(hilo)
        hilo.start()

    for hilo in hilos:
        hilo.join()

    return estados

if __name__ == "__main__":
    resultados = Barrera()
    for resultado in resultados:
        print(resultado)
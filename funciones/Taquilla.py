import threading

def Taquilla():
    boletos_vendidos = 0
    N_HILOS = 5
    M_VENTAS = 1000000
    cerrojo = threading.Lock()

    def ejecutar_venta():
        nonlocal boletos_vendidos
        for _ in range(M_VENTAS):
            with cerrojo:
                boletos_vendidos += 1

    hilos = []
    for _ in range(N_HILOS):
        hilo = threading.Thread(target=ejecutar_venta)
        hilos.append(hilo)
        hilo.start()

    for hilo in hilos:
        hilo.join()

    print(f"Total de boletos vendidos: {boletos_vendidos}")
    return boletos_vendidos

if __name__ == "__main__":
    Taquilla()
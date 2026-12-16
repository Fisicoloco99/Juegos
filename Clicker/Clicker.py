import tkinter as tk
import time



clicks = 0
stickmen_activos = False
tiempo_final = 0
tiempo_stickmen=20

def actualizar_pantalla():
    notificacion.config(text=f"Clicks: {clicks}")


def click_normal():
    global clicks

    if stickmen_activos and time.monotonic() < tiempo_final:
        clicks += 2
    else:
        clicks += 1

    actualizar_pantalla()


def activar_stickmen():
    global stickmen_activos, tiempo_final

    if stickmen_activos:
        return

    stickmen_activos = True
    tiempo_final = time.monotonic() + tiempo_stickmen

    boton_stickmen.config(state="disabled")

    estado.config(text="¡Los stickmen están trabajando!")

    golpe_stickmen()
    actualizar_reloj()


def golpe_stickmen():
    global clicks, stickmen_activos

    if not stickmen_activos:
        return

    restante = tiempo_final - time.monotonic()

    if restante <= 0:
        desactivar_stickmen()
        return

    # Cada golpe automático suma 2 clicks
    clicks += 2
    actualizar_pantalla()

    # Los stickmen vuelven a golpear después de 1 segundo
    ventana.after(1000, golpe_stickmen)


def actualizar_reloj():
    global stickmen_activos

    if not stickmen_activos:
        return

    restante = tiempo_final - time.monotonic()

    if restante <= 0:
        desactivar_stickmen()
        return

    temporizador.config(text=f"Tiempo restante: {int(restante)} segundos")

    ventana.after(200, actualizar_reloj)


def desactivar_stickmen():
    global stickmen_activos

    stickmen_activos = False

    boton_stickmen.config(state="normal")

    estado.config(text="Los stickmen terminaron de trabajar.")
    temporizador.config(text="Bonus finalizado.")

    actualizar_pantalla()


# Ventana principal
ventana = tk.Tk()
ventana.geometry("800x400")
ventana.title("Clicker Game")

# Contador
notificacion = tk.Label(ventana,text="Clicks: 0", font=("Arial", 20))
notificacion.pack(pady=10)

# Botón principal
boton_click = tk.Button(ventana,text="CLICK",bg="#FF0000",fg="#FFFFFF",font=("Arial", 16),command=click_normal)
boton_click.pack(pady=10)

# Botón para activar los stickmen
boton_stickmen = tk.Button(ventana,
    text="ACTIVAR STICKMEN",bg="#00AA00",fg="#FFFFFF",font=("Arial", 14),command=activar_stickmen)
boton_stickmen.pack(pady=10)

# Estado de los stickmen
estado = tk.Label(ventana,text="Los stickmen están descansando.")
estado.pack()

# Temporizador
temporizador = tk.Label(ventana, text="Bonus inactivo.")
temporizador.pack(pady=10)

ventana.mainloop()

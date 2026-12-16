import tkinter as tk
import time
import sqlite3 

clicks = 0
stickmen_activos = False
tiempo_final = 0
tiempo_stickmen=20
necesarios_cliscks=10
necesarios_stickman_timpo=10
necesarios_stickman_clicks=10
clicks_stickman=2

conexion = sqlite3.connect("guardado del clicker.db")  # Abre (o crea) el archivo de base de datos
cursor = conexion.cursor()  # El cursor es el que ejecuta las consultas SQL

# Crea la tabla "personas"
cursor.execute("""CREATE TABLE IF NOT EXISTS informacion(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    clicks INTEGER,
    tiempo_stickmen INTEGER,
    necesarios_cliscks INTEGER,
    necesarios_stickman_timpo INTEGER,
    necesarios_stickman_clicks INTEGER,
    clicks_stickman INTEGER   )""")

conexion.commit()  


#guardado guarda los datos 

def guardar():
    print("asdasdas")
    cursor.execute(
                
    "INSERT INTO informacion (clicks, tiempo_stickmen, necesarios_cliscks, necesarios_stickman_timpo, necesarios_stickman_clicks ,clicks_stickman ) VALUES (?,?,?,?,?,?)",(clicks,tiempo_stickmen, necesarios_cliscks, necesarios_stickman_timpo, necesarios_stickman_clicks, clicks_stickman)
                
    )
    conexion.commit()   
    print("asdasfasdasdas")
    mensaje_guardado.config(text="se a guardado")

#sobre escribe los datos de guardado 

def guardar2():
    cursor.execute("UPDATE informacion SET clicks = ? WHERE id = ?", (clicks,1))
    print("as,fgvf")
    cursor.execute("UPDATE informacion SET tiempo_stickmen = ? WHERE id = ?", (tiempo_stickmen,1))
    cursor.execute("UPDATE informacion SET necesarios_cliscks = ? WHERE id = ?", (necesarios_cliscks,1))
    cursor.execute("UPDATE informacion SET necesarios_stickman_timpo = ? WHERE id = ?", (necesarios_stickman_timpo,1))
    cursor.execute("UPDATE informacion SET  necesarios_stickman_clicks = ? WHERE id = ?", ( necesarios_stickman_clicks,1))
    cursor.execute("UPDATE informacion SET clicks_stickman = ? WHERE id = ?", (clicks_stickman,1))


    print("75345")
    
    
    conexion.commit()


#carga los datos de guardado 

def cargar():
    global clicks, tiempo_stickmen,necesarios_cliscks, necesarios_stickman_timpo, necesarios_stickman_clicks, clicks_stickman
    
    cursor = conexion.cursor()

    cursor.execute("SELECT clicks FROM informacion WHERE id = ?", (1,))
    fila = cursor.fetchone()
    clicks = fila[0] if fila else None

    cursor.execute("SELECT tiempo_stickmen FROM informacion WHERE id = ?", (1,))
    fila = cursor.fetchone()
    tiempo_stickmen = fila[0] if fila else None

    cursor.execute("SELECT necesarios_cliscks FROM informacion WHERE id = ?", (1,))
    fila = cursor.fetchone()
    necesarios_cliscks = fila[0] if fila else None

    cursor.execute("SELECT necesarios_stickman_timpo FROM informacion WHERE id = ?", (1,))
    fila = cursor.fetchone()
    necesarios_stickman_timpo = fila[0] if fila else None

    cursor.execute("SELECT necesarios_stickman_clicks FROM informacion WHERE id = ?", (1,))
    fila = cursor.fetchone()
    necesarios_stickman_clicks = fila[0] if fila else None

    cursor.execute("SELECT clicks_stickman FROM informacion WHERE id = ?", (1,))
    fila = cursor.fetchone()
    clicks_stickman = fila[0] if fila else None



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
    clicks += clicks_stickman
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

# mejora de tiempo de strickman
def mejorar_tiempo_stickman():
    global clicks, necesarios_stickman_timpo, tiempo_stickmen
    if clicks >=necesarios_stickman_timpo:
        tiempo_stickmen+=10
        necesarios_stickman_timpo*=2
        estado_de_mejora.config(text="Has mejorar la duracion de los stickmans")

    else:
        estado_de_mejora.config(text="No tienes suficientes clicks para hacer mejorar la duracion de los stickmans")

#mejora de clicks de stickman
def mejorar_clicks_stickman():
    global clicks, necesarios_stickman_clicks,clicks_stickman
    if clicks >=necesarios_stickman_clicks:
        clicks_stickman+=2
        necesarios_stickman_clicks*=2
        estado_de_mejora.config(text="Has mejorar los golpes de los stickmans")

    else:
        estado_de_mejora.config(text="No tienes suficientes clicks para hacer mejorar los golpes de los stickmans")
# Ventana principal

ventana = tk.Tk()
ventana.geometry("800x400")
ventana.title("Clicker Game")



# Contador
notificacion = tk.Label(ventana,text="Clicks: ", font=("Arial", 20))
notificacion.pack(pady=10)

# Botón principal
boton_click = tk.Button(ventana,text="CLICK",bg="#FF0000",fg="#FFFFFF",font=("Arial", 16),command=click_normal)
boton_click.pack(pady=10)

# Botón para activar los stickmen
boton_stickmen = tk.Button(ventana,
    text="ACTIVAR STICKMEN",bg="#00AA00",fg="#FFFFFF",font=("Arial", 14),command=activar_stickmen)
boton_stickmen.pack(pady=10)

# boton para mejorar de tiempo de los stickman 
boton_stickmen_mejora_tiempo = tk.Button(ventana,
    text="MEJORAR TIEMPO DE LOS STICKMAN",bg="#FF00C8",fg="#FFFFFF",font=("Arial", 12),command=mejorar_tiempo_stickman)
boton_stickmen_mejora_tiempo.pack(pady=10)
#fede estubo aqui :3

#boton de mejora de golpe de los stickman
boton_stickmen_mejora_clicks = tk.Button(ventana,
    text="MEJORAR LOS CLICKS DE LOS STICKMAN",bg="#8C00FF",fg="#FFFFFF",font=("Arial", 10),command=mejorar_clicks_stickman)
boton_stickmen_mejora_clicks.pack(pady=10)

#guardad 

boton_guardar = tk.Button(ventana,
    text="GUARDADR",bg="#EEFF00",fg="#FFFFFF",font=("Arial", 8),command=guardar2)
boton_guardar.pack(pady=10)

# estado de mejora 
estado_de_mejora = tk.Label(ventana,text="")
estado_de_mejora.pack()
#fede estubo aqui :3


# Estado de los stickmen
estado = tk.Label(ventana,text="Los stickmen están descansando.")
estado.pack()

# Temporizador
temporizador = tk.Label(ventana, text="Bonus inactivo.")
temporizador.pack(pady=10)

#mensaje guradado

mensaje_guardado=tk.Label(ventana, text="")
temporizador.pack()

cargar()
notificacion.config(text=f"Clicks: {clicks}")

ventana.mainloop()
def suma(numero1,numero2):
    resultado=numero1+numero2
    return resultado
def resta(numero1,numero2):
    resultado=numero1-numero2
    return resultado 
def multiplicasion(numero1,numero2):
    resultado=numero1*numero2
    return resultado
def dibision(numero1,numero2):
    resultado=numero1/numero2
    return resultado


while True:
    print("======================================================================================================")
    numero1=int(input("primer numero: "))
    numero2=int(input("segundo numero: "))
    signo=input("ingrese el signo: ")
    print("======================================================================================================")
    

    if signo=="+":
        t1=suma(numero1,numero2)
        print(t1)
    elif signo=="-":
        t2=resta(numero1,numero2)
        print(t2)
    elif signo=="*":
        t3=multiplicasion(numero1,numero2)
        print(t3)
    elif signo=="/":
        t4=dibision(numero1,numero2)
        print(t4)
    else:
        print("signo invalido "+str(signo))

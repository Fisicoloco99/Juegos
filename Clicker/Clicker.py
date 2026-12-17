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
capatas_estado=True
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
        clicks_stickman+=4
        necesarios_stickman_clicks*=2
        estado_de_mejora.config(text="Has mejorar los golpes de los stickmans")

    else:
        estado_de_mejora.config(text="No tienes suficientes clicks para hacer mejorar los golpes de los stickmans")

def stickman_capatas():
    global tiempo_stickmen
    print("451231231")
    if capatas_estado:
        restante=tiempo_stickmen+10
        restante*=1000
        ventana.after(restante, boton_stickmen.invoke)

def activar_capatas():
    global capatas_estado
    capatas_estado=True
    stickman_capatas()

def detenes_capatas():
    global capatas_estado
    capatas_estado=False
    stickman_capatas()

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
    text="GUARDADR",bg="#EEFF00",fg="#000000",font=("Arial", 8),command=guardar2)
boton_guardar.pack(pady=10)


#capatas el capatas activa a los steckmans de forma automatica 
boton_capatas = tk.Button(ventana,
    text="ACTIVAR CAPATAS",bg="#FF7300",fg="#FFFFFF",font=("Arial", 6),command=activar_capatas)
boton_capatas.pack(pady=10)

#capatas el capatas activa a los steckmans de forma automatica 
boton_capatas = tk.Button(ventana,
    text="APAGAR CAPATAS",bg="#00FFFF",fg="#FFFFFF",font=("Arial", 4),command=detenes_capatas)
boton_capatas.pack(pady=10)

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

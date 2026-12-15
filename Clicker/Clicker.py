import tkinter as tk
import datetime

clicks = 0

def click_normal():
    global clicks
    if clicks<=50:
        clicks +=1
        notificacion.config(text=f"{clicks}")
    elif clicks > 50:
        clicks+=2
        notificacion.config(text=f"{clicks}")
    else:
        clicks+=1
        notificacion.config(text=f"{clicks}")

ventana = tk.Tk()
ventana.geometry('800x400')
ventana.title("Clicker")
notificacion = tk.Label(ventana,text="")
notificacion.pack()
boton_click = tk.Button(ventana,text="CLICK",bg="#FF0000",fg="#FFFFFF",command=click_normal)
boton_click.pack()
ventana.mainloop()

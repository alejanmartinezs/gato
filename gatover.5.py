import customtkinter as ctk
import random

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

ventana=ctk.CTk()
ventana.title("  Gato ver.5.1")
ventana.geometry("450x250")

#variable global para poder hacer sw
ult_marca=""
marcajugador=""
marcabot=""
turno_jugador=""
def val_ganador():
    
    botones = [boton1, boton2, boton3, boton4, boton5, boton6, boton7, boton8, boton9]
    ganador = [
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6)]
    for posicion1,posicion2,posicion3 in ganador:
        marca1=botones[posicion1].cget("text")
        marca2=botones[posicion2].cget("text")
        marca3=botones[posicion3].cget("text")
        
        if marca1=="X" and marca2=="X"and marca3=="X":
            ventanaganador=ctk.CTkToplevel(ventana)
            ventanaganador.title(" Jugador con marca X ha ganado !!! ")
            ventanaganador.geometry("250x150")
            ventanaganador.attributes("-topmost",True)
            ventanaganador.focus_set()
            ventanaganador.grab_set()
            
            label =ctk.CTkLabel(ventanaganador,text=" Jugador X a ganado!!")
            label.pack(pady=20)
            def cerrar():
                ventanaganador.destroy()#cierra ventana
                ventana.destroy()
                    
            def reinicio():
                global ult_marca
                global marcajugador
                global marcabot
                global turno_jugador
                ult_marca = ""
                marcajugador = ""
                marcabot = ""
                turno_jugador=True
                for boton in botones:
                    boton.configure(state="normal",text="")
                    ventanaganador.destroy()
            botonR = ctk.CTkButton(ventanaganador, text=" Reiniciar ", command=reinicio, width=100)
            botonE = ctk.CTkButton(ventanaganador, text=" Salir", command=cerrar, width=100)
            botonR.pack(side="left",padx=20, pady=10)
            botonE.pack(side="right",padx=20, pady=10)
            return True
###################################################################################################
        if marca1=="O" and marca2=="O"and marca3=="O":
            ventanaganador=ctk.CTkToplevel(ventana)
            ventanaganador.title(" Jugador con marca O ha ganado !!! ")
            ventanaganador.geometry("250x150")
            ventanaganador.attributes("-topmost",True)
            ventanaganador.focus_set()
            ventanaganador.grab_set()
            
            label =ctk.CTkLabel(ventanaganador,text=" Jugador O a ganado!!")
            label.pack(pady=20)
            def cerrar():
                ventanaganador.destroy()#cierra ventana
                ventana.destroy()
                    
            def reinicio():
                global ult_marca
                global marcajugador
                global marcabot
                global turno_jugador
                ult_marca = ""
                marcajugador = ""
                marcabot = ""
                turno_jugador=True
                for boton in botones:
                    boton.configure(state="normal",text="")
                    ventanaganador.destroy()
                    
            botonR = ctk.CTkButton(ventanaganador, text=" Reiniciar ", command=reinicio, width=100)
            botonE = ctk.CTkButton(ventanaganador, text=" Salir", command=cerrar, width=100)
            botonR.pack(side="left",padx=20, pady=10)
            botonE.pack(side="right",padx=20, pady=10)
            return True
####################################################################################################
    cont=0
    for boton in botones:
        if boton.cget("state")=="disabled":
            cont+=1
    if cont==9:
        ventanaganador=ctk.CTkToplevel(ventana)
        ventanaganador.title(" EMPATE!! ")
        ventanaganador.geometry("250x150")
        ventanaganador.attributes("-topmost",True)
        ventanaganador.focus_set()
        ventanaganador.grab_set()
            
        label =ctk.CTkLabel(ventanaganador,text=" BIEN JUGADO, INICIA OTRA RONDA!!! ")
        label1=ctk.CTkLabel(ventanaganador,text="")
        label.pack(pady=20)
        label1.pack(pady=20)
            
        def autoreinicio():
            global ult_marca
            global marcajugador
            global marcabot
            global turno_jugador
            ult_marca = ""
            marcajugador = ""
            marcabot = ""
            turno_jugador=True
            for boton in botones:
                boton.configure(state="normal",text="")
            ventanaganador.destroy()
                
        def contareseg(seg):
            if seg>0:
                label1.configure(text=f"cuenta atras {seg}")
                ventanaganador.after(1000,lambda: contareseg(seg-1))
            else:
                autoreinicio()
        contareseg(5)
        return True
    
    return False

def selecmarca(botonini):
    global ult_marca
    global marcajugador
    global marcabot
    global turno_jugador
    if marcabot=="" and marcajugador=="":
        ventanaselec=ctk.CTkToplevel(ventana)
        ventanaselec.title(" Selecciona tu marca ")
        ventanaselec.geometry("300x150")
        ventanaselec.attributes("-topmost",True)
        
        ##botones marca
        botonX = ctk.CTkButton(ventanaselec, text="X", command=lambda: seleccionar_opcion("X"), width=100)
        botonX.pack(side="left",padx=20, pady=10)
        botonO = ctk.CTkButton(ventanaselec, text="O", command=lambda: seleccionar_opcion("O"), width=100)
        botonO.pack(side="right",padx=20, pady=10)
        def seleccionar_opcion(letra):
            global ult_marca
            global marcabot
            global marcajugador
                
            marcajugador=letra
            marcabot="O" if marcajugador=="X" else "X"
            ult_marca=marcajugador
            botonini.configure(text=marcajugador,state="disabled")
            ventanaselec.destroy()# Cierra la ventana emergente
            juegoterminado=val_ganador()
            if not juegoterminado:
                turnobot()

def turno(botonini):
    global ult_marca, marcajugador, marcabot
    global turno_jugador
    if marcajugador == "" and marcabot == "":
        selecmarca(botonini)
        return
    if not turno_jugador:
        return
    
    botonini.configure(text=marcajugador, state="disabled")
    ult_marca=marcajugador
    juego_terminado=val_ganador()
    if not juego_terminado:
        turno_jugador=False
        ventana.after(400,turnobot)
        
def turnobot():
    global ult_marca, marcajugador, marcabot
    global turno_jugador
    botones = [boton1, boton2, boton3, boton4, boton5, boton6, boton7, boton8, boton9]
    botones_libres=[botonl for botonl in botones if botonl.cget("state")=="normal"]
    if botones_libres:
        elecbot=random.choice(botones_libres)
        elecbot.configure(text=marcabot, state="disabled")
        jueeo_terminado=val_ganador()
        if not jueeo_terminado:
            turno_jugador=True
        
#mensaje arriba botones
etiqueta = ctk.CTkLabel(ventana, text="Bienvenido a GATO !!!")
etiqueta.grid(row=0, column=0, columnspan=3, pady=20, padx=20)


#boton1

boton1 = ctk.CTkButton(ventana, text="Botón 1", command=lambda: turno(boton1), width=100)
boton1.grid(row=1, column=0, padx=10, pady=10)

#boton2
boton2 = ctk.CTkButton(ventana, text="boton 2", command=lambda: turno(boton2), width=100)
boton2.grid(row=1, column=1, padx=10, pady=10)

#boton3
boton3 = ctk.CTkButton(ventana, text="boton 3", command=lambda: turno(boton3), width=100)
boton3.grid(row=1, column=2, padx=10, pady=10)

#boton4
boton4 = ctk.CTkButton(ventana, text="boton 4", command=lambda: turno(boton4), width=100)
boton4.grid(row=2, column=0, padx=10, pady=10)

#boton5
boton5 = ctk.CTkButton(ventana, text="boton 5", command=lambda: turno(boton5), width=100)
boton5.grid(row=2, column=1, padx=10, pady=10)

#boton6
boton6 = ctk.CTkButton(ventana, text="boton 6", command=lambda: turno(boton6), width=100)
boton6.grid(row=2, column=2, padx=10, pady=10)

#boton7
boton7 = ctk.CTkButton(ventana, text="boton 7", command=lambda: turno(boton7), width=100)
boton7.grid(row=3, column=0, padx=10, pady=10)

#boton8
boton8 = ctk.CTkButton(ventana, text="boton 8", command=lambda: turno(boton8), width=100)
boton8.grid(row=3, column=1, padx=10, pady=10)

#boton9
boton9 = ctk.CTkButton(ventana, text="boton 9", command=lambda: turno(boton9), width=100)
boton9.grid(row=3, column=2, padx=10, pady=10)

ventana.grid_columnconfigure((0, 1, 2), weight=1)
def main():
    botones = [boton1, boton2, boton3, boton4, boton5, boton6, boton7, boton8, boton9]
    for boton in botones:
                    boton.configure(state="normal",text="")
    ventana.mainloop()


main()
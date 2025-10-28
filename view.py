import tkinter
class ViewModel:
    def __init__(self,frame):
        self.frame=frame
    
        self.frame.geometry("650x400")
        self.frame.title("Verificador de Expresiones")
        self.frame.resizable(False,False)
        
        #Creacion del mensaje
        self.label1=tkinter.Label(frame, text="Ingrese Expresión:", 
        font=("Segoe UI", 18, "bold"), 
        bg="#f4f4f4", 
        fg="#333333")
        self.label1.grid(row=0, column=0, columnspan=2, pady=(40,10))
        
        #Creacion del boton
        self.button1=tkinter.Button(frame, text="Verificar", 
        bg="#0078D7", 
        fg="white", 
        font=("Segoe UI", 12, "bold"),
        relief="flat",
        activebackground="#005A9E",
        activeforeground="white",
        cursor="hand2",
        width=15,
        height=2)
        self.button1.grid(row=2, column=0, columnspan=2, pady=20)

        #Creacion del mensaje de respuesta
        self.respuesta=tkinter.Label(frame, text="", 
        font=("Segoe UI", 14),
        bg="#f4f4f4",
        fg="#0078D7")
        self.respuesta.grid(row=3,column=5)

        #Creacion de la caja de texto para introducir la expersion
        self.caja_texto=tkinter.Entry(frame, font="Arial 20")
        self.caja_texto.grid(row=1, column=0, columnspan=2, pady=10, ipadx=50, ipady=5)



from view import ViewModel
from model import Stack
import tkinter

class ControllerVerif:
    def __init__(self,view,model):
        self.view=view
        self.model=model
        self.view.button1.config(command=self.ejecutar_button)
        
        
    def  ejecutar_button(self):
           expresion= self.view.caja_texto.get()  
           es_valida=self.model.verificar_expresion(expresion)
           
           if es_valida:
               return self.view.respuesta.config(text="✅ La expresion es correcta", fg="green")
           else:
               return self.view.respuesta.config(text="❌ La expresion tiene \n algun error", fg="red")
             
        
       
      
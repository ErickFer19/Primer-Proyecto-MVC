import tkinter as tk
from model import Stack
from view import ViewModel
from controller import ControllerVerif

if __name__ == "__main__":
    ventana=tk.Tk()
    model=Stack()
    view=ViewModel(ventana)
    controller=ControllerVerif(view,model)
    
    ventana.mainloop()
    
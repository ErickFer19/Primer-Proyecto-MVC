class Stack:
    def __init__(self):
        self.items=[]
        
    def push(self,value):
        self.items.append(value)
        
        
    def pop(self):
       if not self.is_empty(): 
          return self.items.pop()
       return None 
        
    def is_empty(self):
        return len(self.items)==0
    
    def peek(self):
        return self.items[-1] if not self.is_empty() else None
    
    
    def verificar_expresion(self,expresion):
        pares={")":"(", "]":"[", "}":"{"}
        
        pila=Stack()
        
        for caracter in expresion:
            if caracter in '([{':
                pila.push(caracter)
            elif caracter in ')]}':
                if pila.is_empty():
                    return False
                
                tope=pila.pop()
                if pares[caracter] != tope:
                    return False
                
        return pila.is_empty()                
            
        
        
       
            
                
                  
           
            
                    
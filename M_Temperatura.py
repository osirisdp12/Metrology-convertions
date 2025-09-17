#Aquí se generará lo referente a Metrología dimensional

class Temperatura:

    def __init__(self,valor,escala):
        self.valor = valor
        self.escala = escala

    def convertir_aT(self,unidad_esperadaT):
        unidad_esperadaT = unidad_esperadaT.upper()
        
        if self.escala == "C":
            if unidad_esperadaT == "F":
                return self.valor * 9/5 + 32
            elif unidad_esperadaT == "K":
                return self.valor + 273.15
        
        elif self.escala == "F":
            if unidad_esperadaT =="C":
                return (self.valor - 32) * 5/9
            elif unidad_esperadaT =="K":
                return (self.valor -32) *5/9 + 273.15
        elif self.escala == "K":
            if unidad_esperadaT == "C":
                return self.valor -273.15
            elif unidad_esperadaT == "F":
                return (self.valor - 273.15) *1.8 + 32
            
        #Usamos raise para evitar que alguien use una conversión equivocada    
        raise ValueError ("Conversión no soportada")
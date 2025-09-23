class Masa:
    factor = {
        "mg" : 0.000001,
        "g": 0.001,
        "kg": 1,
        "t" : 1000,
        "lb" : 0.453592,
    }


    def __init__(self,valor, unidad):
        self.valor = valor
        self.unidad = unidad.lower()

    
    def convertir_aM(self,unidad_esperadaM):
        unidad_esperadaM = unidad_esperadaM.lower()
        if self.unidad not in Masa.factor or unidad_esperadaM not in Masa.factor:
            raise ValueError("Unidad no soportada")
        
        return self.valor * Masa.factor[self.unidad] / Masa.factor[unidad_esperadaM]
        


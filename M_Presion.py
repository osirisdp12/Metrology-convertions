class Presion:
    factor = {
        "pa": 1,
        "kpa": 1000,
        "mpa": 1000000,
        "bar": 100000,
        "atm": 101325,
        "psi": 6894.76,
        "mmhg": 133.322
    }

    def __init__(self,valor,unidad):
        self.valor = valor
        self.unidad = unidad.lower()

    def convertir_aP(self,unidad_esperadaP):
        unidad_esperadaP = unidad_esperadaP.lower()
        if self.unidad not in Presion.factor or unidad_esperadaP not in Presion.factor:
            raise ValueError("Unidad no manejada.")
        
        return self.valor * Presion.factor[self.unidad] / Presion.factor[unidad_esperadaP]
       
        

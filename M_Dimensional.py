#Aquí se generará lo referente a Metrología dimensional

class Dimensional:
    
    factor={
        "m": 1,
        "cm": 0.01,
        "mm": 0.001,
        "um": 0.000001,
        "in": 0.0254,
        "ft": 0.3048
    }

    def __init__(self, valor, unidad):
        self.valor = valor
        self.unidad = unidad.lower()

    def convertir_aD(self,unidad_esperadaD):
        unidad_esperadaD = unidad_esperadaD.lower()
        if self.unidad not in Dimensional.factor or unidad_esperadaD not in Dimensional.factor:
            raise ValueError("Unidad no soportada")

        en_metros = self.valor * Dimensional.factor[self.unidad]

        return en_metros / Dimensional.factor[unidad_esperadaD]
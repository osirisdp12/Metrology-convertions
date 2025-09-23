class Fuerza:
    factor = {
        "N": 1,
        "kgf": 9.80665,
        "lbf": 4.44822
    }

    def __init__(self, valor, unidad):
        self.valor = valor
        self.unidad = unidad.lower()

    def convertir_aF(self, unidad_esperadaF):
        unidad_esperadaF = unidad_esperadaF.lower()

        if self.unidad not in Fuerza.factor or unidad_esperadaF not in Fuerza.factor:
            raise ValueError("Unidad no soportada")
        return self.valor * Fuerza.factor[self.unidad] / Fuerza.factor[unidad_esperadaF]
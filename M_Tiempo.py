class Tiempo:
    factor = {
        "s": 1,
        "min": 60,
        "h": 3600,
    }

    def __init__(self, valor, unidad):
        self.valor = valor
        self.unidad = unidad.lower()

    def convertir_aTI(self, unidad_esperadaTI):
        unidad_esperadaTI = unidad_esperadaTI.lower()

        if self.unidad not in Tiempo.factor or unidad_esperadaTI not in Tiempo.factor:
            raise ValueError("Unidad no manejada")
        return self.valor * Tiempo.factor[self.unidad] / Tiempo.factor[unidad_esperadaTI]
from M_Dimensional import Dimensional 
from M_Temperatura import Temperatura
from M_Presion import Presion
from M_Masa import Masa
from M_Tiempo import Tiempo
from M_Fuerza import Fuerza

def menu():
    print("\nConversor para metrología")
    print("1. Metrología Dimensional")
    print("2. Metrología en Temperatura")
    print("3. Metrología de Fuerza")
    print("4. Metrología de Masa")
    print("5. Metrología de Tiempo")
    print("6. Metrología de Presion")
    print("7. Salir")
    return input("\nElige una opción: ")

def main():
    while True:
        opcion = menu()
        if opcion == "7":
            print("¡Hasta luego!")
            break

        if opcion == "1":
            while True:
                try:
                    valor = float(input("\nIngresa el valor de la longitud: "))
                    break
                except ValueError:
                    print("\nPor favor, ingresa un número válido")
            while True:
                origen_D = input("\nElige la unidad en la que esta la magnitud (m,cm, mm, um, in, ft): ").lower()
                if origen_D in ["m","cm", "mm", "um", "in", "ft"]:
                    break
                else:
                    print("\nUnidad errónea, elige entre m,cm, mm, um, in, ft")
            while True:
                unidad_esperadaD = input("\nElige la unidad en la quieras convertir (m,cm, mm, um, in, ft): ").lower()   
                if unidad_esperadaD in ["m","cm", "mm", "um", "in", "ft"]:
                    break
                else:
                    print("\nUnidad errónea, elige entre m,cm, mm, um, in, ft")
            d = Dimensional(valor,origen_D)
            try:
                resultado_D = d.convertir_aD(unidad_esperadaD)
                print(f"Resultado: {resultado_D}{unidad_esperadaD}")
            except ValueError as e:
                print(f"Error: {e}")

       
        if opcion == "2":
            while True:
                try:
                    valor = float(input("\nIngresa el valor: "))
                    break
                except ValueError:
                    print("\nPor favor, ingresa un número válido")
                    
            while True:
                origen_T = input("\nElige la unidad (C/F/K): ").upper()
                if origen_T in ["C","F","K"]:
                        break
                else:
                    print("\nUnidad erronea, elige entre C, F o K")
            
            while True:    
                unidad_esperadaT = input("\nElige la unidad a la que lo quieras convertir (C/F/K): ").upper()
                if unidad_esperadaT in ["C","F","K"]:
                    break
                else:
                    print("\nUnidad erronea, elige entre C, F o K")

            t = Temperatura(valor,origen_T)
            try:
                resultado_T = t.convertir_aT(unidad_esperadaT)
                print(f"Resultado: {resultado_T}{unidad_esperadaT}")
            except ValueError as e:
                print(f"Error: {e}")
        
        if opcion == "3":
            while True:
                try:
                    valor = int(input("\nIngresa el valor: "))
                    break
                except ValueError:
                    print("\nPor favor, ingresa un número válido")
            
            while True:
                origen_F = input("\nIngresa la unidad (N, kgf, lbf): ").lower()
                if origen_F in ["N", "kgf", "lbf"]:
                    break
                else:
                    print("\nUnidad erronea, elige entre N, kgf o lbf")
            while True:
                unidad_esperadaF = input("\nIngresa la unidad a la que quieras convertir (N, kgf o lbf): ").lower()
                if unidad_esperadaF in ["N", "kgf", "lbf"]:
                    break
                else:
                    print("\nUnidad erronea, elige entre N, kgf o lbf")

            f = Fuerza(valor, origen_F)
            try:
                resultado_F = f.convertir_aF(unidad_esperadaF)
                print(f"Resultado: {resultado_F}{unidad_esperadaF}")
            except ValueError as e:
                print(f"Error: {e}")

        if opcion == "4":
            while True:
                try:
                    valor = int(input("\nIngresa el valor: "))
                    break
                except ValueError:
                    print("\nPor favor, ingresa un número válido")

            while True:
                origen_M = input("\nElige la unidad (mg, g, kg, T, lb): ").lower()
                if origen_M in ["mg","g", "kg", "T", "lb"]:
                    break
                else:
                    print("\nUnidad erronea, elige entre mg, g, kg, T o lb")
            
            while True:
                unidad_esperadaM = input("\nElige la unidad a la que lo quieras convertir (mg, g, kg, T, lb): ").lower()
                if unidad_esperadaM in ["mg","g", "kg", "T", "lb"]:
                    break
                else:
                    print("\nUnidad erronea, elige entre mg, g, kg, T o lb")

            m = Masa(valor, origen_M)
            try:
                resultado_M = m.convertir_aM(unidad_esperadaM)
                print(f"Resultado: {resultado_M}{unidad_esperadaM}")
            except ValueError as e:
                print(f"Error: {e}")

        if opcion == "5":
            while True:
                try:
                    valor = int(input("\nIngresa el valor: "))
                    break
                except ValueError:
                    print("\nPor favor, ingresa un número válido")
            
            while True:
                origen_TI = input("\nIngresa la unidad (s, min, h): ").lower()
                if origen_TI in ["s", "min", "h"]:
                    break
                else:
                    print("\nUnidad erronea, elige entre s, min u h")
            while True:
                unidad_esperadaTI = input("\nIngresa la unidad a la que quieras convertir (s, min, h): ").lower()
                if unidad_esperadaTI in ["s", "min", "h"]:
                    break
                else:
                    print("\nUnidad erronea, elige entre s, min u h")
            ti= Tiempo(valor, origen_TI)
            try:
                resultado_TI = ti.convertir_aTI(unidad_esperadaTI)
                print(f"Resultado: {resultado_TI}{unidad_esperadaTI}")
            except ValueError as e:
                print(f"Error: {e}")



        if opcion == "6":
            while True:
                try:
                    valor = float(input("\nIngresa el valor: "))
                    break
                except ValueError:
                    print("\nPor favor, ingresa un número válido")
            while True:
                origen_P = input("\nIngresa la unidad (Pa, kPa, MPa, bar, atm, psi, mmHg): ").lower()
                if origen_P in ["pa", "kpa", "mpa", "bar", "atm", "psi", "mmhg"]:
                    break
                else:
                    print("\nUnidad errónea, elige entre Pa, kPa, MPa, bar, atm, psi, mmHg")
            while True:
                unidad_esperadaP = input("\nIngresa la unidad a la que quieras convertir (Pa, kPa, MPa, bar, atm, psi, mmHg): ").lower()
                if unidad_esperadaP in ["pa", "kpa", "mpa", "bar", "atm", "psi", "mmhg"]:
                    break
                else:
                    print("\nUnidad errónea, elige entre Pa, kPa, MPa, bar, atm, psi, mmHg")
            p= Presion(valor,origen_P)
            try:
                resultado_P = p.convertir_aP(unidad_esperadaP)
                print(f"Resultado: {resultado_P}{unidad_esperadaP}")
            except ValueError as e:
                print(f"Error: {e}")

if __name__ == "__main__":
    main()
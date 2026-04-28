class Trabajo:
    def __init__(self, código = 0, descripción = "", areaSolicitante = "", plazasRequeridas = 0, sueldo = 0):
        self.código = código
        self.descripción = descripción
        self.areaSolicitante = areaSolicitante
        self.plazasRequeridas = plazasRequeridas
        self.sueldo = sueldo

    def __str__(self):
        return f"Código: {self.código}\nDescripción: {self.descripción}\nÁrea Solicitante: {self.areaSolicitante}\nPlazas Requeridas: {self.plazasRequeridas}\nSueldo: {self.sueldo}"
    
    def __repr__(self):
        return f"Trabajo(código={self.código}, descripción={self.descripción}, areaSolicitante={self.areaSolicitante}, plazasRequeridas={self.plazasRequeridas}, sueldo={self.sueldo})"
    
def buscaTrabajo(lst, trabj) -> bool:
    for t in lst:
        if t.código == trabj.código and t.descripción == trabj.descripción and t.areaSolicitante == trabj.areaSolicitante and t.plazasRequeridas == trabj.plazasRequeridas and t.sueldo == trabj.sueldo:
            return True
    return False

def ordSelect(lst):
    n = len(lst)
    for mn in range(n-1):
        posMenor = mn
        for i in range(mn+1, n):
            if lst[i].código < lst[posMenor].código:
                posMenor = i
        lst[mn], lst[posMenor] = lst[posMenor], lst[mn]


lst = []
while True:
    opc = int(input("1. AgregaPuesto, 2. MostrarTodo, 3. BorraPuesto, 4. BuscaSueldo. 5. PuestosAContratar. 6. Salir."))
    if opc == 1:
        código = int(input("Ingrese código del puesto de trabajo: "))
        descripción = input("Ingrese descripción del puesto de trabajo: ")
        areaSolicitante = input("Ingrese área solicitante del puesto de trabajo: ")
        plazasRequeridas = int(input("Ingrese número de plazas requeridas para el puesto de trabajo: "))
        sueldo = float(input("Ingrese sueldo del puesto de trabajo: "))
        nuevo = Trabajo(código, descripción, areaSolicitante, plazasRequeridas, sueldo)
        if not buscaTrabajo(lst, nuevo):
            print(nuevo)
            lst.append(Trabajo(código, descripción, areaSolicitante, plazasRequeridas, sueldo))
            print(len(lst))
    
    elif opc == 2:
        print(lst)
    
    elif opc == 3:
        ordSelect(lst)
        eliminarPuesto = int(input("Ingrese código del puesto de trabajo a eliminar: "))
        for idx, q in enumerate(lst):
            if q.código == eliminarPuesto:
                del lst[idx]
                print("Puesto de trabajo eliminado.")
                break
from ModPizzaPedidos import *

class PizzeriaController:
    def __init__(self):
       self.menu_file="menu.json"
       self.ventas_file="ventas.json"
       self.menu=[]
       self.cargar_menu()
       self.pedido_actual=Pedido()

    def cargar_menu(self):
        if os.path.exists(self.menu_file):
            with open(self.menu_file,"r")  as f:
                datos=json.load(f)
                self.menu=[Pizza(p["nombre"],p["precio_base"],p["ingredientes"])]
        else:
             self.menu = [
                Pizza("Muzzarella", 8.50, ["Salsa", "Muzzarella", "Aceitunas"]),
                Pizza("Pepperoni", 10.00, ["Salsa", "Muzzarella", "Pepperoni"]),
                Pizza("Vegetariana", 9.50, ["Salsa", "Muzzarella", "Pimientos"])
            ]            
             self.guardar_menu_inicial()
    def guardar_menu_inicial(self):
        with open(self.menu_file, "w", encoding="utf-8") as f:
            # CORREGIDO: Se cambió 'p' por 'pizza_obj' de forma consistente
            json.dump([pizza_obj.to_dict() for pizza_obj in self.menu], f, indent=4, ensure_ascii=False)

    def registrar_venta(self):
        ventas = []
        if os.path.exists(self.ventas_file):
            with open(self.ventas_file, "r", encoding="utf-8") as f:
                try:
                    ventas = json.load(f)
                except json.JSONDecodeError:
                    ventas = []
        
        ventas.append(self.pedido_actual.to_dict())
        with open(self.ventas_file, "w", encoding="utf-8") as f:
            json.dump(ventas, f, indent=4, ensure_ascii=False)

def mostrar_menu(self):
        print("\n" + "--- NUESTRO MENÚ ---".center(50))
        for idx, pizza in enumerate(self.menu, 1):
            print(f"{idx:<3} | {pizza}")

def ejecutar(self):
        while True:
            print("\n*** PIZZERÍA JSON ***\n1. Ver Menú\n2. Agregar Pizza\n3. Ver Factura\n4. Pagar y Salir")
            opcion = input("Seleccione (1-4): ").strip()
            if opcion == "1":
                self.mostrar_menu()
            elif opcion == "2":
                self.procesar_seleccion()
            elif opcion == "3":
                self.pedido_actual.mostrar_factura()
            elif opcion == "4":
                if self.pedido_actual.items:
                    self.pedido_actual.mostrar_factura()
                    self.registrar_venta()
                    print("¡Venta guardada con éxito en ventas.json!")
                else:
                    print("Gracias por visitarnos.")
                break

def procesar_seleccion(self):
        self.mostrar_menu()
        try:
            id_pizza = int(input("ID pizza: "))
            if 1 <= id_pizza <= len(self.menu):
                cantidad = int(input("Cantidad: "))
                if cantidad > 0:
                    self.pedido_actual.agregar_pizza(self.menu[id_pizza - 1], cantidad)
                    print("Pizza agregada al carrito.")
        except ValueError:
            print("Entrada inválida.")
if __name__ == "__main__":
   PizzeriaController().ejecutar()
import json
import os
print("--- EL SCRIPT ESTÁ FUNCIONANDO CORRECTAMENTE ---")
class Pizza:
    def __init__(self, nombre: str, precio_base: float, ingredientes: list):
        self.nombre = nombre
        self.precio_base = precio_base
        self.ingredientes = ingredientes

    def to_dict(self):
        return {
            "nombre": self.nombre, 
            "precio_base": self.precio_base, 
            "ingredientes": self.ingredientes
        }

    def __str__(self):
        ing_str = ", ".join(self.ingredientes)
        return f"{self.nombre:<15} | ${self.precio_base:<6.2f} | ({ing_str})"


class Pedido:
    def __init__(self):
        self.items = []
        self.iva_factor = 0.21

    def agregar_pizza(self, pizza_objeto: Pizza, cantidad: int):
        self.items.append({"pizza": pizza_objeto, "cantidad": cantidad})

    def calcular_subtotal(self) -> float:
        return sum(item["pizza"].precio_base * item["cantidad"] for item in self.items)

    def calcular_total(self) -> float:
        return self.calcular_subtotal() * (1 + self.iva_factor)

    def to_dict(self):
        return {
            "items": [{"pizza": item["pizza"].nombre, "cantidad": item["cantidad"]} for item in self.items],
            "subtotal": self.calcular_subtotal(),
            "total": self.calcular_total()
        }

    def mostrar_factura(self):
        if not self.items:
            print("\n No hay productos en el pedido actual.")
            return
        print("\n" + "="*45 + "\n          RESUMEN DE TU FACTURA\n" + "="*45)
        for item in self.items:
            pizza_actual = item["pizza"]
            cant = item["cantidad"]
            print(f"{cant}x {pizza_actual.nombre:<12} -> Subtotal: ${pizza_actual.precio_base * cant:.2f}")
        print("-"*45)
        print(f"TOTAL A PAGAR (Con IVA):  ${self.calcular_total():.2f}\n" + "="*45)


class PizzeriaController:
    def __init__(self):
        self.menu_file = "menu.json"
        self.ventas_file = "ventas.json"
        self.menu = []
        self.cargar_menu()
        self.pedido_actual = Pedido()

    def cargar_menu(self):
        if os.path.exists(self.menu_file):
            with open(self.menu_file, "r", encoding="utf-8") as archivo_lectura:
                datos = json.load(archivo_lectura)
                # Aquí se removieron los bucles inline conflictivos por un desarrollo explícito
                self.menu = []
                for item_menu in datos:
                    nueva_pizza = Pizza(item_menu["nombre"], item_menu["precio_base"], item_menu["ingredientes"])
                    self.menu.append(nueva_pizza)
        else:
            self.menu = [
                Pizza("Muzzarella", 8.50, ["Salsa", "Muzzarella", "Aceitunas"]),
                Pizza("Pepperoni", 10.00, ["Salsa", "Muzzarella", "Pepperoni"]),
                Pizza("Vegetariana", 9.50, ["Salsa", "Muzzarella", "Pimientos"])
            ]
            self.guardar_menu_inicial()

    def guardar_menu_inicial(self):
        with open(self.menu_file, "w", encoding="utf-8") as archivo_escritura:
            lista_diccionarios = []
            for pizza_item in self.menu:
                lista_diccionarios.append(pizza_item.to_dict())
            json.dump(lista_diccionarios, archivo_escritura, indent=4, ensure_ascii=False)

    def registrar_venta(self):
        ventas = []
        if os.path.exists(self.ventas_file):
            with open(self.ventas_file, "r", encoding="utf-8") as archivo_ventas:
                try:
                    ventas = json.load(archivo_ventas)
                except json.JSONDecodeError:
                    ventas = []
        
        ventas.append(self.pedido_actual.to_dict())
        with open(self.ventas_file, "w", encoding="utf-8") as archivo_escritura_ventas:
            json.dump(ventas, archivo_escritura_ventas, indent=4, ensure_ascii=False)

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

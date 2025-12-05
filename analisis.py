import pandas as pd
def analiza_ventas(ventas):
    """Lee el CSV de ventas y realiza un analisis usando pandas."""
    try:
        df = pd.DataFrame(ventas)
        if df.empty:
            print("No hay datos de ventas para analizar.")
            return
        print("\n---- Analisis de Ventas ----")
        #Crear columna Total
        total = total_ventas(ventas)
        print(f"El total general de ventas es: ${total:.2f}")
        
        #producto mas vendido
        producto_mas_vendido = df.groupby('Producto')['Cantidad'].sum().idxmax()
        print(f"El producto más vendido es: {producto_mas_vendido}")
        
        #producto con mayores ingresos
        producto_top = df("subtotal").max()
        fila_venta_max = df.loc["subtotal"].idxmax()
        producto_mayor_ingreso = df.groupby('Producto')["Subtotal"].sum().idxmax()
        print(f"El producto con mayores ingresos es: {producto_mayor_ingreso}")
        cliente_top = df.groupby('Cliente')["Subtotal"].sum().idxmax()
        print(f"El cliente que más ha comprado es: {cliente_top}")
        
        
        
    except Exception as e:
        print(f"Error al analizar las ventas: {e}")
        
        
def total_ventas(ventas):
    """Calcula y muestra el total de ventas."""
    try:
        df = ventas
        df['Total'] = df['Cantidad'] * df['Precio']
        total = df['Subtotal'].sum()
        return total
        print(f"El total general de ventas es: ${total_general:.2f}")
    except Exception as e:
        print(f"Error al calcular el total de ventas: {e}")
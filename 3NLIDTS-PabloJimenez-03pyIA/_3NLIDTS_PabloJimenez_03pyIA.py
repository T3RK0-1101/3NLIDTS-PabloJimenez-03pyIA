import tkinter as tk
from tkinter import messagebox

def celsius_a_fahrenheit_kelvin(celsius):
    """Convierte Celsius a Fahrenheit y Kelvin."""
    fahrenheit = (celsius * 9/5) + 32
    kelvin = celsius + 273.15
    return fahrenheit, kelvin

def fahrenheit_a_celsius_kelvin(fahrenheit):
    """Convierte Fahrenheit a Celsius y Kelvin."""
    celsius = (fahrenheit - 32) * 5/9
    kelvin = (fahrenheit - 32) * 5/9 + 273.15
    return celsius, kelvin

def kelvin_a_celsius_fahrenheit(kelvin):
    """Convierte Kelvin a Celsius y Fahrenheit."""
    celsius = kelvin - 273.15
    fahrenheit = (celsius * 9/5) + 32
    return celsius, fahrenheit

# --- Logica de la Aplicacion ---

def calcular_temps():
    """Maneja la logica principal para calcular y mostrar las temperaturas."""
    try:
        if tbCelcius.get():
            celsius_val = float(tbCelcius.get())
            fahrenheit_val, kelvin_val = celsius_a_fahrenheit_kelvin(celsius_val)
            tbFahrenheit.delete(0, tk.END)
            tbFahrenheit.insert(0, f"{fahrenheit_val:.2f}")
            tbKelvin.delete(0, tk.END)
            tbKelvin.insert(0, f"{kelvin_val:.2f}")

        elif tbFahrenheit.get():
            fahrenheit_val = float(tbFahrenheit.get())
            celsius_val, kelvin_val = fahrenheit_a_celsius_kelvin(fahrenheit_val)
            tbCelcius.delete(0, tk.END)
            tbCelcius.insert(0, f"{celsius_val:.2f}")
            tbKelvin.delete(0, tk.END)
            tbKelvin.insert(0, f"{kelvin_val:.2f}")

        elif tbKelvin.get():
            kelvin_val = float(tbKelvin.get())
            celsius_val, fahrenheit_val = kelvin_a_celsius_fahrenheit(kelvin_val)
            tbCelcius.delete(0, tk.END)
            tbCelcius.insert(0, f"{celsius_val:.2f}")
            tbFahrenheit.delete(0, tk.END)
            tbFahrenheit.insert(0, f"{fahrenheit_val:.2f}")

        else:
            messagebox.showwarning("Advertencia", "Por favor, ingrese un valor para calcular.")

    except ValueError:
        messagebox.showerror("Error", "Por favor, ingrese un numero valido.")

def limpiar():
    """Borra el contenido de todos los campos de entrada."""
    tbCelcius.delete(0, tk.END)
    tbFahrenheit.delete(0, tk.END)
    tbKelvin.delete(0, tk.END)

# --- Configuracion de la Ventana Principal (GUI) ---

ventana = tk.Tk()
ventana.title("Conversor de Temperatura")
ventana.configure(bg="#F0F0F0")  # Fondo gris 

# Creacion de etiquetas y campos de entrada en un bucle para optimizar el codigo
nombres = ["Celsius", "Fahrenheit", "Kelvin"]
campos = []
for i, nombre in enumerate(nombres):
    tk.Label(ventana, text=f"{nombre}:", font=("Helvetica", 12), bg="#F0F0F0").grid(row=i, column=0, padx=10, pady=10, sticky="e")
    campo = tk.Entry(ventana, width=25, font=("Helvetica", 12))
    campo.grid(row=i, column=1, padx=10, pady=10)
    campos.append(campo)

tbCelcius, tbFahrenheit, tbKelvin = campos

# Creacion de botones
btnCalcular = tk.Button(ventana, text="Calcular", command=calcular_temps, bg="#4CAF50", fg="white", font=("Helvetica", 12, "bold"))
btnLimpiar = tk.Button(ventana, text="Limpiar", command=limpiar, bg="#E91E63", fg="white", font=("Helvetica", 12, "bold"))

btnCalcular.grid(row=3, column=0, columnspan=2, pady=10, padx=5, sticky="we")
btnLimpiar.grid(row=4, column=0, columnspan=2, pady=5, padx=5, sticky="we")

ventana.mainloop()

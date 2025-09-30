import tkinter as tk
from tkinter import messagebox
import threading
import time

# Diccionario con los tipos de cocción y sus tiempos en segundos
COCINAS = {
    "Blanco básico": 18 * 60,
    "Integral": 40 * 60,
    "Al vapor": 25 * 60,
    "Risotto": 20 * 60
}

class Timer:
    def __init__(self, master, tipo_arroz, tiempo):
        self.master = master
        self.tipo_arroz = tipo_arroz
        self.tiempo_inicial = tiempo
        self.tiempo_restante = tiempo
        self.corriendo = False
        self.thread = None

        # Crear elementos UI
        self.frame = tk.Frame(master)
        self.frame.pack(pady=10)

        self.label_tipo = tk.Label(self.frame, text=tipo_arroz, font=('Arial', 14, 'bold'))
        self.label_tipo.pack()

        self.label_tiempo = tk.Label(self.frame, text=self.formatear_tiempo(tiempo), font=('Arial', 20))
        self.label_tiempo.pack()

        self.boton_inicio = tk.Button(self.frame, text="Iniciar", command=self.toggle_timer)
        self.boton_inicio.pack()

        self.boton_reset = tk.Button(self.frame, text="Resetear", command=self.reset_timer)
        self.boton_reset.pack(pady=5)

    def formatear_tiempo(self, segundos):
        minutos = segundos // 60
        segs = segundos % 60
        return f"{minutos:02}:{segs:02}"

    def actualizar_tiempo(self):
        while self.corriendo and self.tiempo_restante > 0:
            time.sleep(1)
            self.tiempo_restante -= 1
            self.label_tiempo.config(text=self.formatear_tiempo(self.tiempo_restante))
        
        if self.tiempo_restante <= 0 and self.corriendo:
            self.corriendo = False
            self.boton_inicio.config(text="Iniciar")
            self.label_tiempo.config(text="¡Listo!")
            messagebox.showinfo("Cocción completa", f"El arroz '{self.tipo_arroz}' está listo.")

    def toggle_timer(self):
        if not self.corriendo:
            self.corriendo = True
            self.boton_inicio.config(text="Pausar")
            self.thread = threading.Thread(target=self.actualizar_tiempo)
            self.thread.start()
        else:
            self.corriendo = False
            self.boton_inicio.config(text="Iniciar")

    def reset_timer(self):
        self.corriendo = False
        self.tiempo_restante = self.tiempo_inicial
        self.label_tiempo.config(text=self.formatear_tiempo(self.tiempo_restante))
        self.boton_inicio.config(text="Iniciar")

# Crear la ventana principal
def main():
    root = tk.Tk()
    root.title("Temporizador de cocción de arroz")

    # Crear un temporizador por cada tipo de arroz
    for tipo, tiempo in COCINAS.items():
        Timer(root, tipo, tiempo)

    root.mainloop()

if __name__ == "__main__":
    main()

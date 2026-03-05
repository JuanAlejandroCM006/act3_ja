import tkinter as tk
from typing import Callable, Optional


class BotonComponente(tk.Canvas):
    """Componente reutilizable con forma configurable: elipse, rectángulo o hexágono."""

    FORMAS_VALIDAS = {"elipse", "rectangulo", "hexagono"}

    def __init__(
        self,
        master,
        texto: str = "Botón",
        forma: str = "rectangulo",
        ancho: int = 160,
        alto: int = 60,
        color_fondo: str = "#2F80ED",
        color_texto: str = "white",
        color_hover: str = "#1C60B3",
        comando: Optional[Callable[[], None]] = None,
        **kwargs,
    ):
        super().__init__(master, width=ancho, height=alto, highlightthickness=0, **kwargs)

        self._texto = texto
        self._forma = forma.lower()
        self._ancho = ancho
        self._alto = alto
        self._color_fondo = color_fondo
        self._color_texto = color_texto
        self._color_hover = color_hover
        self._comando = comando

        self._id_figura = None
        self._id_texto = None

        self._validar_forma(self._forma)
        self._dibujar()

        # Eventos del componente
        self.bind("<Button-1>", self._evento_click)
        self.bind("<Enter>", self._evento_enter)
        self.bind("<Leave>", self._evento_leave)
        self.bind("<Configure>", self._evento_resize)

    # ---------------------- Métodos de comportamiento ----------------------
    def set_forma(self, forma: str):
        forma = forma.lower()
        self._validar_forma(forma)
        self._forma = forma
        self._dibujar()

    def set_texto(self, texto: str):
        self._texto = texto
        self._dibujar()

    def set_comando(self, comando: Optional[Callable[[], None]]):
        self._comando = comando

    def set_colores(self, color_fondo: str, color_texto: Optional[str] = None, color_hover: Optional[str] = None):
        self._color_fondo = color_fondo
        if color_texto is not None:
            self._color_texto = color_texto
        if color_hover is not None:
            self._color_hover = color_hover
        self._dibujar()

    # ---------------------- Métodos de render ----------------------
    def _validar_forma(self, forma: str):
        if forma not in self.FORMAS_VALIDAS:
            raise ValueError(f"Forma no válida: '{forma}'. Use: {', '.join(self.FORMAS_VALIDAS)}")

    def _dibujar(self):
        self.delete("all")

        w = self.winfo_width() if self.winfo_width() > 1 else self._ancho
        h = self.winfo_height() if self.winfo_height() > 1 else self._alto

        margen = 4
        x1, y1, x2, y2 = margen, margen, w - margen, h - margen

        if self._forma == "elipse":
            self._id_figura = self.create_oval(x1, y1, x2, y2, fill=self._color_fondo, outline="")
        elif self._forma == "rectangulo":
            self._id_figura = self.create_rectangle(x1, y1, x2, y2, fill=self._color_fondo, outline="")
        elif self._forma == "hexagono":
            dx = (x2 - x1) * 0.2
            puntos = [
                x1 + dx, y1,
                x2 - dx, y1,
                x2, (y1 + y2) / 2,
                x2 - dx, y2,
                x1 + dx, y2,
                x1, (y1 + y2) / 2,
            ]
            self._id_figura = self.create_polygon(puntos, fill=self._color_fondo, outline="")

        self._id_texto = self.create_text(
            w / 2,
            h / 2,
            text=self._texto,
            fill=self._color_texto,
            font=("Arial", 12, "bold"),
        )

    # ---------------------- Eventos ----------------------
    def _evento_click(self, _event):
        if callable(self._comando):
            self._comando()

    def _evento_enter(self, _event):
        if self._id_figura:
            self.itemconfig(self._id_figura, fill=self._color_hover)

    def _evento_leave(self, _event):
        if self._id_figura:
            self.itemconfig(self._id_figura, fill=self._color_fondo)

    def _evento_resize(self, _event):
        self._dibujar()


# ---------------------- Ejemplo de uso ----------------------
def demo():
    root = tk.Tk()
    root.title("Actividad 3 - Componente Propio")
    root.geometry("700x360")
    root.configure(bg="#f5f6fa")

    estado = tk.StringVar(value="Haz clic en un botón")

    def accion(nombre):
        estado.set(f"Evento click: {nombre}")

    marco_botones = tk.Frame(root, bg="#f5f6fa")
    marco_botones.pack(pady=40)

    boton_elipse = BotonComponente(
        marco_botones,
        texto="Elipse",
        forma="elipse",
        color_fondo="#27AE60",
        color_hover="#1B8A4A",
        comando=lambda: accion("Elipse"),
    )
    boton_elipse.grid(row=0, column=0, padx=20)

    boton_rectangulo = BotonComponente(
        marco_botones,
        texto="Rectángulo",
        forma="rectangulo",
        color_fondo="#2D9CDB",
        color_hover="#237AA9",
        comando=lambda: accion("Rectángulo"),
    )
    boton_rectangulo.grid(row=0, column=1, padx=20)

    boton_hexagono = BotonComponente(
        marco_botones,
        texto="Hexágono",
        forma="hexagono",
        color_fondo="#9B51E0",
        color_hover="#7A3FB4",
        comando=lambda: accion("Hexágono"),
    )
    boton_hexagono.grid(row=0, column=2, padx=20)

    etiqueta_estado = tk.Label(root, textvariable=estado, font=("Arial", 12), bg="#f5f6fa", fg="#2c3e50")
    etiqueta_estado.pack(pady=25)

    root.mainloop()


if __name__ == "__main__":
    demo()

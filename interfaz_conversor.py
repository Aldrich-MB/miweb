import tkinter as tk
from tkinter import messagebox, ttk
import conversor


class ConversorApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Conversor Texto - Sistemas Numéricos")
        self.root.geometry("760x560")
        self.root.minsize(640, 480)

        # Paleta oscura
        self.bg_main = "#1e1e1e"
        self.bg_panel = "#252526"
        self.bg_input = "#2d2d30"
        self.fg_text = "#f3f3f3"
        self.fg_muted = "#a0a0a0"
        self.accent = "#0e639c"
        self.accent_hover = "#1177bb"
        self.border = "#3c3c3c"

        self.root.configure(bg=self.bg_main)
        self._configurar_estilos()
        self._construir_interfaz()

    def _configurar_estilos(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Modo.TRadiobutton",
            background=self.bg_panel,
            foreground=self.fg_text,
            font=("Segoe UI", 10),
            padding=(8, 6),
        )
        style.map(
            "Modo.TRadiobutton",
            background=[("active", self.bg_input)],
            foreground=[("active", "#ffffff")],
        )

    def _construir_interfaz(self):
        # Encabezado
        header = tk.Frame(self.root, bg=self.bg_panel, padx=18, pady=12)
        header.pack(fill="x")

        tk.Label(
            header,
            text="CONVERSOR TEXTO — SISTEMAS NUMÉRICOS",
            bg=self.bg_panel,
            fg=self.fg_text,
            font=("Segoe UI", 13, "bold"),
        ).pack(anchor="w")

        tk.Label(
            header,
            text="Convierte entre texto, binario y hexadecimal o usa detección automática",
            bg=self.bg_panel,
            fg=self.fg_muted,
            font=("Segoe UI", 9),
        ).pack(anchor="w", pady=(2, 0))

        # Contenedor principal
        body = tk.Frame(self.root, bg=self.bg_main, padx=18, pady=14)
        body.pack(fill="both", expand=True)

        # Selector de modo
        modo_box = tk.LabelFrame(
            body,
            text=" Modo de conversión ",
            bg=self.bg_panel,
            fg=self.fg_text,
            font=("Segoe UI", 10, "bold"),
            bd=1,
            relief="solid",
            padx=10,
            pady=8,
        )
        modo_box.pack(fill="x", pady=(0, 12))

        self.modo_var = tk.StringVar(value="auto")
        opciones = [
            ("1. Texto a Binario", "texto_bin"),
            ("2. Binario a Texto", "bin_texto"),
            ("3. Texto a Hexadecimal", "texto_hex"),
            ("4. Hexadecimal a Texto", "hex_texto"),
            ("5. Detección automática", "auto"),
        ]

        fila_1 = tk.Frame(modo_box, bg=self.bg_panel)
        fila_1.pack(fill="x")
        fila_2 = tk.Frame(modo_box, bg=self.bg_panel)
        fila_2.pack(fill="x")

        for idx, (texto_op, valor_op) in enumerate(opciones):
            parent = fila_1 if idx < 3 else fila_2
            ttk.Radiobutton(
                parent,
                text=texto_op,
                value=valor_op,
                variable=self.modo_var,
                style="Modo.TRadiobutton",
                command=self._actualizar_ayuda,
            ).pack(side="left", padx=(0, 12))

        # Entrada
        entrada_top = tk.Frame(body, bg=self.bg_main)
        entrada_top.pack(fill="x")

        tk.Label(
            entrada_top,
            text="Entrada",
            bg=self.bg_main,
            fg=self.fg_text,
            font=("Segoe UI", 10, "bold"),
        ).pack(side="left")

        self.lbl_ayuda = tk.Label(
            entrada_top,
            text="Ingresa texto, binario separado por espacios o hexadecimal (ej. 486F6C61)",
            bg=self.bg_main,
            fg=self.fg_muted,
            font=("Segoe UI", 9),
        )
        self.lbl_ayuda.pack(side="right")

        self.txt_entrada = tk.Text(
            body,
            height=5,
            bg=self.bg_input,
            fg=self.fg_text,
            insertbackground=self.fg_text,
            relief="flat",
            font=("Consolas", 11),
            padx=10,
            pady=8,
            wrap="word",
        )
        self.txt_entrada.pack(fill="x", pady=(6, 10))
        self.txt_entrada.focus_set()

        # Botones de acción
        acciones = tk.Frame(body, bg=self.bg_main)
        acciones.pack(fill="x", pady=(0, 12))

        btn_convertir = tk.Button(
            acciones,
            text="Convertir",
            bg=self.accent,
            fg="#ffffff",
            activebackground=self.accent_hover,
            activeforeground="#ffffff",
            relief="flat",
            font=("Segoe UI", 10, "bold"),
            padx=18,
            pady=7,
            cursor="hand2",
            command=self.convertir,
        )
        btn_convertir.pack(side="left")

        btn_copiar = tk.Button(
            acciones,
            text="Copiar resultado",
            bg=self.bg_panel,
            fg=self.fg_text,
            activebackground=self.bg_input,
            activeforeground=self.fg_text,
            relief="flat",
            font=("Segoe UI", 10),
            padx=14,
            pady=7,
            cursor="hand2",
            command=self.copiar_resultado,
        )
        btn_copiar.pack(side="left", padx=(8, 0))

        btn_limpiar = tk.Button(
            acciones,
            text="Limpiar",
            bg=self.bg_panel,
            fg=self.fg_text,
            activebackground=self.bg_input,
            activeforeground=self.fg_text,
            relief="flat",
            font=("Segoe UI", 10),
            padx=14,
            pady=7,
            cursor="hand2",
            command=self.limpiar,
        )
        btn_limpiar.pack(side="right")

        # Salida
        salida_top = tk.Frame(body, bg=self.bg_main)
        salida_top.pack(fill="x")

        tk.Label(
            salida_top,
            text="Resultado",
            bg=self.bg_main,
            fg=self.fg_text,
            font=("Segoe UI", 10, "bold"),
        ).pack(side="left")

        self.lbl_meta = tk.Label(
            salida_top,
            text="",
            bg=self.bg_main,
            fg=self.fg_muted,
            font=("Segoe UI", 9),
        )
        self.lbl_meta.pack(side="right")

        self.txt_salida = tk.Text(
            body,
            height=8,
            bg=self.bg_panel,
            fg="#d4d4d4",
            insertbackground=self.fg_text,
            relief="flat",
            font=("Consolas", 11),
            padx=10,
            pady=8,
            wrap="word",
            state="disabled",
        )
        self.txt_salida.pack(fill="both", expand=True, pady=(6, 0))

    def _actualizar_ayuda(self):
        ayudas = {
            "texto_bin": "Ingresa el texto que deseas convertir a binario",
            "bin_texto": "Ingresa el binario separado por espacios",
            "texto_hex": "Ingresa el texto que deseas convertir a hexadecimal",
            "hex_texto": "Ingresa el hexadecimal (ej. 486F6C61)",
            "auto": "Ingresa texto, binario o hexadecimal para detección automática",
        }
        self.lbl_ayuda.config(text=ayudas.get(self.modo_var.get(), ""))

    def _escribir_salida(self, contenido: str, meta: str = ""):
        self.txt_salida.config(state="normal")
        self.txt_salida.delete("1.0", "end")
        self.txt_salida.insert("1.0", contenido)
        self.txt_salida.config(state="disabled")
        self.lbl_meta.config(text=meta)

    def convertir(self):
        entrada = self.txt_entrada.get("1.0", "end-1c")
        if not entrada.strip():
            messagebox.showwarning("Entrada vacía", "Escribe algún valor antes de convertir.")
            return

        modo = self.modo_var.get()

        try:
            if modo == "texto_bin":
                resultado = conversor.texto_a_binario(entrada)
                self._escribir_salida(resultado, f"Longitud: {len(resultado)} caracteres")

            elif modo == "bin_texto":
                resultado = conversor.binario_a_texto(entrada.strip())
                self._escribir_salida(resultado, f"Longitud: {len(resultado)} caracteres")

            elif modo == "texto_hex":
                resultado = conversor.texto_a_hexadecimal(entrada)
                self._escribir_salida(resultado, f"Longitud: {len(resultado)} caracteres")

            elif modo == "hex_texto":
                resultado = conversor.hexadecimal_a_texto(entrada.strip())
                self._escribir_salida(resultado, f"Longitud: {len(resultado)} caracteres")

            elif modo == "auto":
                formato = conversor.detectar_formato(entrada.strip())
                formato_upper = formato.upper()

                if formato == "binario":
                    resultado = conversor.binario_a_texto(entrada.strip())
                    self._escribir_salida(resultado, f"Formato detectado: {formato_upper}")
                elif formato == "hexadecimal":
                    resultado = conversor.hexadecimal_a_texto(entrada.strip())
                    self._escribir_salida(resultado, f"Formato detectado: {formato_upper}")
                else:
                    binario = conversor.texto_a_binario(entrada)
                    hexa = conversor.texto_a_hexadecimal(entrada)
                    salida = f"Binario:\n{binario}\n\nHexadecimal:\n{hexa}"
                    self._escribir_salida(salida, f"Formato detectado: {formato_upper}")

        except Exception as e:
            self._escribir_salida("", "")
            messagebox.showerror("Error en la conversión", str(e))

    def copiar_resultado(self):
        contenido = self.txt_salida.get("1.0", "end-1c")
        if not contenido.strip():
            return
        self.root.clipboard_clear()
        self.root.clipboard_append(contenido)
        self.lbl_meta.config(text="Copiado al portapapeles")

    def limpiar(self):
        self.txt_entrada.delete("1.0", "end")
        self._escribir_salida("", "")
        self.txt_entrada.focus_set()


if __name__ == "__main__":
    root = tk.Tk()
    app = ConversorApp(root)
    root.mainloop()
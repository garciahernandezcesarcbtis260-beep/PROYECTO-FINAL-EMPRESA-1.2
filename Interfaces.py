import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk

# -------------------------
# CENTRAR VENTANA
# -------------------------
def centrar_ventana(ventana, ancho=700, alto=600):
    pantalla_ancho = ventana.winfo_screenwidth()
    pantalla_alto = ventana.winfo_screenheight()
    x = (pantalla_ancho // 2) - (ancho // 2)
    y = (pantalla_alto // 2) - (alto // 2)
    ventana.geometry(f"{ancho}x{alto}+{x}+{y}")

# -------------------------
# LIMPIAR CONTENEDOR
# -------------------------
def limpiar_contenedor():
    for widget in contenedor.winfo_children():
        widget.destroy()

# -------------------------
# MENÚ LATERAL
# -------------------------
def mostrar_menu():
    global menu_visible
    if not menu_visible:
        menu_frame.place(x=0, y=60)
        menu_visible = True
    else:
        menu_frame.place_forget()
        menu_visible = False

# -------------------------
# INICIO
# -------------------------
def mostrar_inicio():
    limpiar_contenedor()
    frame = tk.Frame(contenedor, bg="white", padx=20, pady=20)
    frame.pack(expand=True)

    tk.Label(frame, text="Misión de Fresita Make Up", font=("Arial", 16, "bold"), bg="white").pack(pady=10)
    tk.Label(frame,
             text=("Brindar a cada clienta productos de maquillaje accesibles, de calidad y en tendencia, "
                   "ofreciendo una experiencia de compra cercana y confiable."),
             wraplength=600, justify="center", font=("Arial", 12), bg="white").pack(pady=5)

    ttk.Separator(frame, orient="horizontal").pack(fill="x", pady=15)

    tk.Label(frame, text="Visión de Fresita Make Up", font=("Arial", 16, "bold"), bg="white").pack(pady=10)
    tk.Label(frame,
             text=("Convertirse en un emprendimiento juvenil sólido y reconocido en el mundo de la belleza."),
             wraplength=600, justify="center", font=("Arial", 12), bg="white").pack(pady=5)

    ttk.Separator(frame, orient="horizontal").pack(fill="x", pady=15)

    tk.Label(frame, text="Datos de la Empresa", font=("Arial", 16, "bold"), bg="white").pack(pady=10)
    tk.Label(frame, text="Dirección: CBTIS 260", bg="white", font=("Arial", 12)).pack(pady=2)
    tk.Label(frame, text="Teléfono: 9292938547", bg="white", font=("Arial", 12)).pack(pady=2)
    tk.Label(frame, text="Código Postal: 72490", bg="white", font=("Arial", 12)).pack(pady=2)

# -------------------------
# REGISTRO
# -------------------------
def mostrar_registro():
    limpiar_contenedor()

    tk.Label(contenedor, text="Registro de Empleado", font=("Arial", 18, "bold"), bg="white").pack(pady=10)

    tk.Label(contenedor, text="Nombre de usuario:", font=("Arial", 12), bg="white").pack(pady=5)
    entrada_usuario = tk.Entry(contenedor, font=("Arial", 12))
    entrada_usuario.pack(pady=5)

    tk.Label(contenedor, text="Contraseña:", font=("Arial", 12), bg="white").pack(pady=5)
    entrada_contra = tk.Entry(contenedor, font=("Arial", 12), show="*")
    entrada_contra.pack(pady=5)

    def registrar_usuario():
        usuario = entrada_usuario.get().strip()
        contra = entrada_contra.get().strip()
        if usuario and contra:
            with open("empleados.txt", "a", encoding="utf-8") as f:
                f.write(f"{usuario},{contra}\n")
            messagebox.showinfo("Registro exitoso", "Empleado registrado correctamente")
            entrada_usuario.delete(0, tk.END)
            entrada_contra.delete(0, tk.END)
        else:
            messagebox.showwarning("Error", "Complete todos los campos antes de registrar.")

    tk.Button(contenedor, text="Registrar", font=("Arial", 12, "bold"),
              bg="#fcd4ec", command=registrar_usuario).pack(pady=10)

# -------------------------
# LOGIN
# -------------------------
def mostrar_login():
    limpiar_contenedor()

    tk.Label(contenedor, text="Inicio de Sesión (Empleados)", font=("Arial", 18, "bold"), bg="white").pack(pady=10)

    tk.Label(contenedor, text="Usuario:", font=("Arial", 12), bg="white").pack(pady=5)
    usuario = tk.Entry(contenedor, font=("Arial", 12))
    usuario.pack(pady=5)

    tk.Label(contenedor, text="Contraseña:", font=("Arial", 12), bg="white").pack(pady=5)
    contraseña = tk.Entry(contenedor, font=("Arial", 12), show="*")
    contraseña.pack(pady=5)

    def verificar_login():
        u, c = usuario.get().strip(), contraseña.get().strip()
        try:
            with open("empleados.txt", "r", encoding="utf-8") as f:
                for linea in f:
                    guardado_u, guardado_c = linea.strip().split(",")
                    if u == guardado_u and c == guardado_c:
                        messagebox.showinfo("Bienvenido", f"Acceso concedido, bienvenido {u}")
                        return
            messagebox.showerror("Error", "Usuario o contraseña incorrectos")
        except FileNotFoundError:
            messagebox.showwarning("Sin registros", "No hay empleados registrados todavía.")

    tk.Button(contenedor, text="Iniciar Sesión", command=verificar_login,
              font=("Arial", 12, "bold"), bg="#fcd4ec").pack(pady=10)

# -------------------------
# CONTACTO
# -------------------------
def mostrar_contacto():
    limpiar_contenedor()

    tk.Label(contenedor, text="Formulario de Contacto", font=("Arial", 18, "bold"), bg="white").pack(pady=10)

    tk.Label(contenedor, text="Nombre:", font=("Arial", 12), bg="white").pack(pady=5)
    nombre = tk.Entry(contenedor, font=("Arial", 12))
    nombre.pack(pady=5)

    tk.Label(contenedor, text="Correo:", font=("Arial", 12), bg="white").pack(pady=5)
    correo = tk.Entry(contenedor, font=("Arial", 12))
    correo.pack(pady=5)

    tk.Label(contenedor, text="Comentario:", font=("Arial", 12), bg="white").pack(pady=5)
    comentario = tk.Entry(contenedor, font=("Arial", 12))
    comentario.pack(pady=5)

    def enviar_contacto():
        if nombre.get() and correo.get() and comentario.get():
            messagebox.showinfo("Enviado", "Su comentario ha sido enviado correctamente")
            nombre.delete(0, tk.END)
            correo.delete(0, tk.END)
            comentario.delete(0, tk.END)
        else:
            messagebox.showwarning("Atención", "Complete todos los campos antes de enviar.")

    tk.Button(contenedor, text="Enviar", font=("Arial", 12, "bold"), bg="#fcd4ec",
              command=enviar_contacto).pack(pady=10)

# -------------------------
# INVENTARIO
# -------------------------
def mostrar_inventario():
    limpiar_contenedor()

    tk.Label(contenedor, text="Inventario de Productos", font=("Arial", 18, "bold"), bg="white").pack(pady=10)

    columnas = ("ID", "Producto", "Categoría", "Stock", "Precio")
    tabla = ttk.Treeview(contenedor, columns=columnas, show="headings", height=10)

    for col in columnas:
        tabla.heading(col, text=col)
        tabla.column(col, anchor="center", width=120)

    datos = [
        (1, "Labial Rosa", "Labios", 25, "$60"),
        (2, "Base Líquida", "Rostro", 15, "$120"),
        (3, "Sombras Neón", "Ojos", 10, "$95"),
        (4, "Rímel Waterproof", "Ojos", 30, "$80"),
        (5, "Rubor Coral", "Rostro", 18, "$70"),
        (6, "Delineador Negro", "Ojos", 22, "$55"),
        (7, "Brocha Kabuki", "Herramientas", 14, "$90"),
        (8, "Gloss Transparente", "Labios", 20, "$65"),
        (9, "Corrector Líquido", "Rostro", 12, "$85"),
        (10, "Paleta Nude", "Ojos", 9, "$150")
    ]

    for d in datos:
        tabla.insert("", "end", values=d)

    tabla.pack(pady=10)

    def editar_celda(event):
        item = tabla.identify_row(event.y)
        columna = tabla.identify_column(event.x)
        if not item or not columna:
            return

        col = int(columna.replace("#", "")) - 1
        valor_actual = tabla.item(item, "values")[col]

        x, y, ancho, alto = tabla.bbox(item, columna)
        entrada = tk.Entry(contenedor, width=15)
        entrada.place(x=x + 40, y=y + 180, width=ancho, height=alto)
        entrada.insert(0, valor_actual)
        entrada.focus()

        def guardar_edicion(event):
            nuevo_valor = entrada.get()
            valores = list(tabla.item(item, "values"))
            valores[col] = nuevo_valor
            tabla.item(item, values=valores)
            entrada.destroy()

        entrada.bind("<Return>", guardar_edicion)

    tabla.bind("<Double-1>", editar_celda)

# -------------------------
# REGISTRO DE VENTAS
# -------------------------
def mostrar_registro_ventas():
    limpiar_contenedor()

    tk.Label(contenedor, text="Registro de Ventas", font=("Arial", 18, "bold"), bg="white").pack(pady=10)

    frame = tk.Frame(contenedor, bg="white")
    frame.pack(pady=5)

    tk.Label(frame, text="Nombre del Cliente:", bg="white", font=("Arial", 12)).grid(row=0, column=0, sticky="w", pady=5)
    entry_cliente = tk.Entry(frame, font=("Arial", 12))
    entry_cliente.grid(row=0, column=1)

    tk.Label(frame, text="Producto:", bg="white", font=("Arial", 12)).grid(row=1, column=0, sticky="w", pady=5)
    entry_producto = tk.Entry(frame, font=("Arial", 12))
    entry_producto.grid(row=1, column=1)

    tk.Label(frame, text="Cantidad:", bg="white", font=("Arial", 12)).grid(row=2, column=0, sticky="w", pady=5)
    entry_cantidad = tk.Entry(frame, font=("Arial", 12))
    entry_cantidad.grid(row=2, column=1)

    tk.Label(frame, text="Precio:", bg="white", font=("Arial", 12)).grid(row=3, column=0, sticky="w", pady=5)
    entry_precio = tk.Entry(frame, font=("Arial", 12))
    entry_precio.grid(row=3, column=1)

    tk.Label(contenedor, text="Factura Generada:", bg="white", font=("Arial", 12, "bold")).pack(pady=10)
    factura = tk.Text(contenedor, width=50, height=10, font=("Arial", 12))
    factura.pack()

    def calcular_total():
        cliente = entry_cliente.get()
        producto = entry_producto.get()
        cantidad = entry_cantidad.get()
        precio = entry_precio.get()

        try:
            cantidad = int(cantidad)
            precio = float(precio)
            total = cantidad * precio

            factura.delete("1.0", tk.END)
            factura.insert(tk.END, "---------- FACTURA ----------\n")
            factura.insert(tk.END, f"Cliente: {cliente}\n")
            factura.insert(tk.END, f"Producto: {producto}\n")
            factura.insert(tk.END, f"Cantidad: {cantidad}\n")
            factura.insert(tk.END, f"Precio: ${precio:.2f}\n")
            factura.insert(tk.END, f"TOTAL A PAGAR: ${total:.2f}\n")
            factura.insert(tk.END, "\nVenta registrada ✔")

        except:
            factura.delete("1.0", tk.END)
            factura.insert(tk.END, "ERROR: Verifica los datos ingresados")

    tk.Button(contenedor, text="Calcular Total", bg="#fcd4ec", font=("Arial", 12, "bold"),
              command=calcular_total).pack(pady=10)

# ==========================================================
# VENTANA PRINCIPAL
# ==========================================================
ventana = tk.Tk()
ventana.title("Fresita Make Up")
ventana.configure(bg="white")
centrar_ventana(ventana)

# -------------------------
# ENCABEZADO
# -------------------------
header = tk.Frame(ventana, bg="pink", height=60)
header.pack(fill="x")

tk.Label(header, text="Fresita Make Up", bg="pink", font=("Arial", 20, "bold")).pack(pady=10)

# Botón menú
boton_menu = tk.Button(header, text="☰", bg="pink", font=("Arial", 16, "bold"),
                       bd=0, command=mostrar_menu)
boton_menu.place(x=10, y=10)

# -------------------------
# CONTENEDOR PRINCIPAL
# -------------------------
contenedor = tk.Frame(ventana, bg="white")
contenedor.pack(expand=True, fill="both")

# -------------------------
# FOOTER CON REDES
# -------------------------
footer = tk.Frame(ventana, bg="pink", height=40)
footer.pack(fill="x", side="bottom")

try:
    img_copy = Image.open("copyrigt.png")
    img_copy = img_copy.resize((30, 30), Image.Resampling.LANCZOS)
    img_copy_tk = ImageTk.PhotoImage(img_copy)
    tk.Label(footer, image=img_copy_tk, bg="pink").pack(side="left", padx=10)
except:
    tk.Label(footer, text="copyrigt.png", bg="pink").pack(side="left", padx=10)

frame_redes = tk.Frame(footer, bg="pink")
frame_redes.pack(side="right", padx=10)

imagenes_redes = ["facebook.png", "instagram.png"]
imgs_redes_tk = []

for nombre in imagenes_redes:
    try:
        img = Image.open(nombre)
        img = img.resize((25, 25), Image.Resampling.LANCZOS)
        img_tk = ImageTk.PhotoImage(img)
        imgs_redes_tk.append(img_tk)
        tk.Label(frame_redes, image=img_tk, bg="pink").pack(side="left", padx=5)
    except:
        tk.Label(frame_redes, text=f"[{nombre}]", bg="pink").pack(side="left", padx=5)

# -------------------------
# MENÚ LATERAL
# -------------------------
menu_frame = tk.Frame(ventana, bg="#fcd4ec", width=180, height=600)
menu_visible = False

opciones = [
    ("Inicio", mostrar_inicio),
    ("Registro", mostrar_registro),
    ("Login", mostrar_login),
    ("Contacto", mostrar_contacto),
    ("Inventario", mostrar_inventario),
    ("Registro de Ventas", mostrar_registro_ventas)
]

for texto, comando in opciones:
    tk.Button(menu_frame, text=texto, bg="#fcd4ec", font=("Arial", 12, "bold"),
              relief="flat", command=comando).pack(fill="x", pady=5)

# Mostrar inicio por defecto
mostrar_inicio()

# -------------------------
# LOOP PRINCIPAL
# -------------------------
ventana.mainloop()

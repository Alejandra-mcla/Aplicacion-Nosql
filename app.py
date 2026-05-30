import tkinter as tk
from tkinter import ttk, messagebox
from tinydb import TinyDB, Query

# Aquí se crea la base de datos en un archivo JSON
# TinyDB lo guarda como documentos, por eso funciona como NoSQL
db = TinyDB("alumnos.json")
Alumno = Query()


# Esta función limpia las cajas de texto
def limpiar_campos():
    entrada_matricula.delete(0, tk.END)
    entrada_nombre.delete(0, tk.END)
    entrada_carrera.delete(0, tk.END)
    entrada_semestre.delete(0, tk.END)
    entrada_correo.delete(0, tk.END)
    entrada_promedio.delete(0, tk.END)


# Aquí se cargan los alumnos guardados en la tabla
def mostrar_alumnos():
    for fila in tabla.get_children():
        tabla.delete(fila)

    alumnos = db.all()

    for alumno in alumnos:
        tabla.insert("", tk.END, values=(
            alumno.get("matricula", ""),
            alumno.get("nombre", ""),
            alumno.get("carrera", ""),
            alumno.get("semestre", ""),
            alumno.get("correo", ""),
            alumno.get("promedio", "")
        ))


# Función para guardar un alumno nuevo
def guardar_alumno():
    matricula = entrada_matricula.get().strip()
    nombre = entrada_nombre.get().strip()
    carrera = entrada_carrera.get().strip()
    semestre = entrada_semestre.get().strip()
    correo = entrada_correo.get().strip()
    promedio = entrada_promedio.get().strip()

    # Estos datos los puse como obligatorios
    if matricula == "" or nombre == "" or carrera == "":
        messagebox.showwarning("Aviso", "Llena matrícula, nombre y carrera.")
        return

    # Revisamos que no se repita la matrícula
    existe = db.search(Alumno.matricula == matricula)

    if existe:
        messagebox.showwarning("Aviso", "Ya existe un alumno con esa matrícula.")
        return

    alumno = {
        "matricula": matricula,
        "nombre": nombre,
        "carrera": carrera,
        "semestre": semestre,
        "correo": correo,
        "promedio": promedio
    }

    db.insert(alumno)

    messagebox.showinfo("Correcto", "Alumno guardado correctamente.")
    limpiar_campos()
    mostrar_alumnos()


# Busca al alumno por medio de la matrícula
def buscar_alumno():
    matricula = entrada_matricula.get().strip()

    if matricula == "":
        messagebox.showwarning("Aviso", "Escribe una matrícula para buscar.")
        return

    resultado = db.search(Alumno.matricula == matricula)

    if resultado:
        alumno = resultado[0]

        entrada_nombre.delete(0, tk.END)
        entrada_carrera.delete(0, tk.END)
        entrada_semestre.delete(0, tk.END)
        entrada_correo.delete(0, tk.END)
        entrada_promedio.delete(0, tk.END)

        entrada_nombre.insert(0, alumno.get("nombre", ""))
        entrada_carrera.insert(0, alumno.get("carrera", ""))
        entrada_semestre.insert(0, alumno.get("semestre", ""))
        entrada_correo.insert(0, alumno.get("correo", ""))
        entrada_promedio.insert(0, alumno.get("promedio", ""))

        messagebox.showinfo("Resultado", "Alumno encontrado.")
    else:
        messagebox.showinfo("Resultado", "No se encontró el alumno.")


# Actualiza los datos de un alumno que ya existe
def actualizar_alumno():
    matricula = entrada_matricula.get().strip()

    if matricula == "":
        messagebox.showwarning("Aviso", "Escribe la matrícula del alumno.")
        return

    resultado = db.search(Alumno.matricula == matricula)

    if not resultado:
        messagebox.showwarning("Aviso", "No existe un alumno con esa matrícula.")
        return

    db.update({
        "nombre": entrada_nombre.get().strip(),
        "carrera": entrada_carrera.get().strip(),
        "semestre": entrada_semestre.get().strip(),
        "correo": entrada_correo.get().strip(),
        "promedio": entrada_promedio.get().strip()
    }, Alumno.matricula == matricula)

    messagebox.showinfo("Correcto", "Alumno actualizado correctamente.")
    limpiar_campos()
    mostrar_alumnos()


# Elimina un alumno usando su matrícula
def eliminar_alumno():
    matricula = entrada_matricula.get().strip()

    if matricula == "":
        messagebox.showwarning("Aviso", "Escribe la matrícula del alumno.")
        return

    resultado = db.search(Alumno.matricula == matricula)

    if not resultado:
        messagebox.showwarning("Aviso", "No existe un alumno con esa matrícula.")
        return

    respuesta = messagebox.askyesno("Confirmar", "¿Seguro que quieres eliminar este alumno?")

    if respuesta:
        db.remove(Alumno.matricula == matricula)
        messagebox.showinfo("Correcto", "Alumno eliminado correctamente.")
        limpiar_campos()
        mostrar_alumnos()


# Con esto al dar clic en un registro se pasan los datos al formulario
def seleccionar_alumno(event):
    seleccionado = tabla.focus()

    if seleccionado:
        valores = tabla.item(seleccionado, "values")

        limpiar_campos()

        entrada_matricula.insert(0, valores[0])
        entrada_nombre.insert(0, valores[1])
        entrada_carrera.insert(0, valores[2])
        entrada_semestre.insert(0, valores[3])
        entrada_correo.insert(0, valores[4])
        entrada_promedio.insert(0, valores[5])


# Aquí empieza la ventana principal de la aplicación
ventana = tk.Tk()
ventana.title("Aplicación NoSQL - Alumnos")
ventana.geometry("850x530")
ventana.resizable(False, False)

titulo = tk.Label(
    ventana,
    text="Gestión de alumnos con base de datos NoSQL",
    font=("Arial", 15, "bold")
)
titulo.pack(pady=10)


# Esta parte es el formulario donde se escriben los datos
marco_formulario = tk.Frame(ventana)
marco_formulario.pack(pady=5)

tk.Label(marco_formulario, text="Matrícula:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
entrada_matricula = tk.Entry(marco_formulario, width=28)
entrada_matricula.grid(row=0, column=1, padx=5, pady=5)

tk.Label(marco_formulario, text="Nombre:").grid(row=1, column=0, padx=5, pady=5, sticky="e")
entrada_nombre = tk.Entry(marco_formulario, width=28)
entrada_nombre.grid(row=1, column=1, padx=5, pady=5)

tk.Label(marco_formulario, text="Carrera:").grid(row=2, column=0, padx=5, pady=5, sticky="e")
entrada_carrera = tk.Entry(marco_formulario, width=28)
entrada_carrera.grid(row=2, column=1, padx=5, pady=5)

tk.Label(marco_formulario, text="Semestre:").grid(row=0, column=2, padx=5, pady=5, sticky="e")
entrada_semestre = tk.Entry(marco_formulario, width=28)
entrada_semestre.grid(row=0, column=3, padx=5, pady=5)

tk.Label(marco_formulario, text="Correo:").grid(row=1, column=2, padx=5, pady=5, sticky="e")
entrada_correo = tk.Entry(marco_formulario, width=28)
entrada_correo.grid(row=1, column=3, padx=5, pady=5)

tk.Label(marco_formulario, text="Promedio:").grid(row=2, column=2, padx=5, pady=5, sticky="e")
entrada_promedio = tk.Entry(marco_formulario, width=28)
entrada_promedio.grid(row=2, column=3, padx=5, pady=5)


# Botones principales de la app
marco_botones = tk.Frame(ventana)
marco_botones.pack(pady=10)

tk.Button(marco_botones, text="Guardar", width=12, command=guardar_alumno).grid(row=0, column=0, padx=4)
tk.Button(marco_botones, text="Buscar", width=12, command=buscar_alumno).grid(row=0, column=1, padx=4)
tk.Button(marco_botones, text="Actualizar", width=12, command=actualizar_alumno).grid(row=0, column=2, padx=4)
tk.Button(marco_botones, text="Eliminar", width=12, command=eliminar_alumno).grid(row=0, column=3, padx=4)
tk.Button(marco_botones, text="Limpiar", width=12, command=limpiar_campos).grid(row=0, column=4, padx=4)
tk.Button(marco_botones, text="Mostrar todos", width=12, command=mostrar_alumnos).grid(row=0, column=5, padx=4)


# Aquí va la tabla donde se muestran los alumnos guardados
columnas = ("matricula", "nombre", "carrera", "semestre", "correo", "promedio")

tabla = ttk.Treeview(ventana, columns=columnas, show="headings", height=12)

tabla.heading("matricula", text="Matrícula")
tabla.heading("nombre", text="Nombre")
tabla.heading("carrera", text="Carrera")
tabla.heading("semestre", text="Semestre")
tabla.heading("correo", text="Correo")
tabla.heading("promedio", text="Promedio")

tabla.column("matricula", width=100)
tabla.column("nombre", width=160)
tabla.column("carrera", width=150)
tabla.column("semestre", width=80)
tabla.column("correo", width=220)
tabla.column("promedio", width=80)

tabla.pack(pady=10)

# Para seleccionar un alumno con clic y editarlo más fácil
tabla.bind("<ButtonRelease-1>", seleccionar_alumno)


# Al abrir el programa carga lo que ya esté guardado en alumnos.json
mostrar_alumnos()

ventana.mainloop()
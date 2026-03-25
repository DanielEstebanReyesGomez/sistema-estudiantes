# 🎓 Sistema de Gestión Básica de Estudiantes

Programa en Python que permite registrar estudiantes, calcular su promedio y determinar su estado académico desde la terminal.

---

## 📌 Funcionalidades

* Registrar estudiantes
* Validar datos (edad y notas)
* Calcular promedio de 3 notas
* Evaluar estado académico:

  * ✅ Aprobado (>= 4.0)
  * ⚠️ En recuperación (>= 3.0 y < 4.0)
  * ❌ Reprobado (< 3.0)
* Registrar múltiples estudiantes mediante un menú
* Mostrar resumen final del grupo
* Mostrar listado detallado de estudiantes

---

## 🧮 Fórmula utilizada

```
promedio = (nota1 + nota2 + nota3) / 3
```

---

## 📁 Estructura de datos

Cada estudiante se almacena como un diccionario en una lista:

```python
{
  "nombre": "Ana",
  "edad": 20,
  "notas": [4.5, 3.8, 4.2],
  "promedio": 4.17,
  "estado": "Aprobado"
}
```

Esto permite manejar mejor la información y facilita futuras mejoras como:

* Guardado en archivos
* Uso de bases de datos
* Generación de reportes

---

## ▶️ Ejecución del programa

1. Asegúrate de tener Python instalado
2. Abre la terminal en la carpeta del proyecto
3. Ejecuta:

```
python main.py
```

---

## 📊 Ejemplo de uso

```
===== SISTEMA DE ESTUDIANTES =====

Ingrese el nombre del estudiante: Ana
Ingrese la edad: 20
Ingrese nota 1: 4.5
Ingrese nota 2: 3.8
Ingrese nota 3: 4.2

Promedio del estudiante: 4.17
Estado académico: Aprobado
```

---

## 📊 Resumen final

Al finalizar el programa se muestra:

* Total de estudiantes registrados
* Promedio general del grupo
* Lista detallada de estudiantes

---

## 🛠️ Tecnologías utilizadas

* Python 3

---

## 📦 Estructura del proyecto

```
sistema-estudiantes/
│
├── main.py
└── README.md
```

---

## 👨‍💻 Autor

* Daniel Esteban Reyes Gómez

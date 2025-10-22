# 🩺 Proyecto: Detección temprana de enfermedades cardiovasculares con Apache Spark

## 📖 Descripción del proyecto

Esta aplicación implementa un proceso **batch de Big Data** utilizando **Apache Spark (PySpark)** para analizar grandes volúmenes de datos clínicos relacionados con enfermedades cardiovasculares.  
El objetivo es **procesar, limpiar, transformar y analizar** un conjunto de datos público con registros médicos, identificando patrones y niveles de riesgo cardiovascular.  

El proyecto toma como base el dataset **Cardiovascular Disease Dataset** de [Kaggle](https://www.kaggle.com/datasets/sulianova/cardiovascular-disease-dataset), que contiene información de más de **70.000 pacientes**, incluyendo variables como:

- Edad, sexo, peso, altura  
- Presión arterial sistólica y diastólica  
- Niveles de colesterol y glucosa  
- Hábitos (tabaquismo, alcohol, actividad física)  
- Diagnóstico cardiovascular (0 = No, 1 = Sí)

El sistema ejecuta un flujo de procesamiento **en modo batch**, generando resultados estadísticos y datos limpios para su análisis posterior.

---

## ⚙️ Flujo de la solución

1. **Carga del dataset**  
   Se lee el archivo `cardio_train.csv` desde la fuente original (Kaggle) usando `SparkSession.read.csv()`.

2. **Limpieza de datos**  
   - Eliminación de duplicados.  
   - Renombrado de columnas para mayor legibilidad.  
   - Filtrado de valores fuera de rango en presión arterial.  
   - Creación de una nueva columna con el **Índice de Masa Corporal (IMC)**.

3. **Transformación y enriquecimiento**  
   Se agrega una columna `risk_level` que clasifica a cada paciente en nivel **Bajo**, **Moderado** o **Alto** según su IMC, presión arterial y colesterol.

4. **Análisis exploratorio (EDA)**  
   - Estadísticas descriptivas (media, desviación estándar, conteo).  
   - Distribución de registros por nivel de riesgo.  
   - Promedios de presión arterial y IMC por grupo.

5. **Almacenamiento de resultados**  
   - Dataset limpio en formato **Parquet** (`output/cleaned_data.parquet`).  
   - Resumen estadístico en formato **CSV** (`output/summary_statistics.csv`).

---

## 🧱 Estructura del proyecto

```bash
cardio_spark_app/
│
├── data/
│   └── cardio_train.csv              # dataset original
│
├── output/
│   ├── cleaned_data.parquet          # datos procesados
│   └── summary_statistics.csv        # estadísticas
│
├── main.py                           # script principal del proyecto
├── requirements.txt                  # dependencias del entorno
└── README.md                         # documentación del proyecto
```

---

## 💻 Instalación y configuración del entorno (venv)

Esta sección describe cómo configurar el entorno virtual de Python utilizando **venv** para ejecutar correctamente la aplicación desarrollada con **Apache Spark (PySpark)**.

### 🧩 1️⃣ Requisitos previos

Antes de comenzar, asegúrate de tener instalados los siguientes componentes:

- **Python 3.8 o superior**
- **Java JDK 8 o superior** (requerido por Apache Spark)
- **Pip** actualizado a la última versión

Verifica las versiones instaladas ejecutando los siguientes comandos en la terminal:

```bash
python --version
java -version
```

Si alguno no está instalado, descárgalo desde los sitios oficiales:

- [Python Downloads](https://www.python.org/downloads/)
- [Java JDK Downloads](https://www.oracle.com/java/technologies/javase-downloads.html)

---

### 🧱 2️⃣ Crear un entorno virtual

Ubícate en la raíz del proyecto y ejecuta el siguiente comando:

```bash
python3 -m venv venv
```

Esto creará una carpeta llamada `venv/` donde se almacenarán las dependencias del proyecto.

Estructura esperada del proyecto:

```bash
cardio_spark_app/
├── venv/                       # entorno virtual
├── data/                       # dataset original
├── output/                     # resultados procesados
├── main.py                     # script principal
├── requirements.txt             # dependencias
└── README.md
```

---

### ⚙️ 3️⃣ Activar el entorno virtual

#### 🪟 En **Windows (CMD o PowerShell)**:
```bash
venv\Scripts\activate
```

#### 🍎 En **macOS / Linux**:
```bash
source venv/bin/activate
```

Una vez activado, el nombre del entorno aparecerá al inicio de la línea de comandos, por ejemplo:

```
(venv) C:\Users\$USER\cardio_spark_app>
```

---

### 📦 4️⃣ Instalar dependencias del proyecto

Con el entorno activado, instala las librerías necesarias desde el archivo `requirements.txt`:

```bash
pip install -r requirements.txt
```

Si aún no tienes el archivo, puedes instalar manualmente PySpark y luego generarlo:

```bash
pip install pyspark
pip freeze > requirements.txt
```

---

### 🧪 5️⃣ Verificar la instalación

Para comprobar que PySpark se ha instalado correctamente, ejecuta:

```bash
python -c "import pyspark; print(pyspark.__version__)"
```

Deberías ver en consola algo similar a:

```
3.5.1
```

---

### 🧹 6️⃣ Desactivar el entorno virtual

Cuando termines de trabajar, puedes salir del entorno con:

```bash
deactivate
```

---

## 🚀 Ejecución del proyecto

Asegúrate de tener el dataset `cardio_train.csv` dentro de la carpeta `data/` y luego ejecuta el script principal:

```bash
python3 main.py
```

Los resultados se almacenarán en la carpeta `output/`:

- `cleaned_data.parquet` → datos limpios y enriquecidos  
- `summary_statistics.csv` → estadísticas agregadas por nivel de riesgo




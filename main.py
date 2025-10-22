# ==============================================
#  Aplicación Batch en PySpark - Enfermedades Cardiovasculares
# ==============================================

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, when, avg, count, mean, stddev, round

# ==============================================
# 1. Inicializar sesión Spark
# ==============================================
spark = SparkSession.builder \
    .appName("CardiovascularDiseaseBatchProcessing") \
    .config("spark.driver.memory", "4g") \
    .getOrCreate()

# ==============================================
# 2. Cargar el conjunto de datos
# ==============================================
# Fuente original: https://www.kaggle.com/datasets/sulianova/cardiovascular-disease-dataset
data_path = "data/cardio_train.csv"

# El dataset tiene delimitador ";"
df = spark.read.csv(data_path, header=True, inferSchema=True, sep=';')

print("Total de registros cargados:", df.count())
print("Número de columnas:", len(df.columns))

# ==============================================
# 3. Limpieza de datos
# ==============================================
# Renombrar columnas para mejor legibilidad
df = df.withColumnRenamed("ap_hi", "systolic_bp") \
       .withColumnRenamed("ap_lo", "diastolic_bp") \
       .withColumnRenamed("cholesterol", "cholesterol_level") \
       .withColumnRenamed("gluc", "glucose_level")

# Eliminar duplicados
df = df.dropDuplicates()

# Filtrar valores fuera de rango (presión arterial negativa o incoherente)
df = df.filter((col("systolic_bp") > 50) & (col("systolic_bp") < 250))
df = df.filter((col("diastolic_bp") > 40) & (col("diastolic_bp") < 150))

# Crear columna IMC (Índice de Masa Corporal)
df = df.withColumn("bmi", round(col("weight") / ((col("height") / 100) ** 2), 2))

# Crear columna categórica de riesgo
df = df.withColumn(
    "risk_level",
    when((col("bmi") >= 30) | (col("systolic_bp") > 140) | (col("cholesterol_level") > 1), "Alto")
    .when((col("bmi") >= 25) | (col("systolic_bp") > 120), "Moderado")
    .otherwise("Bajo")
)

# ==============================================
# 4. Análisis exploratorio de datos (EDA)
# ==============================================
print("Resumen de estadísticas principales:")
df.describe(["age", "systolic_bp", "diastolic_bp", "bmi"]).show()

# Contar registros por nivel de riesgo
df.groupBy("risk_level").count().show()

# Promedio de presión arterial por diagnóstico cardiovascular
df.groupBy("cardio").agg(
    round(mean("systolic_bp"), 2).alias("avg_systolic"),
    round(mean("diastolic_bp"), 2).alias("avg_diastolic"),
    round(mean("bmi"), 2).alias("avg_bmi")
).show()

# ==============================================
# 5. Almacenamiento de resultados
# ==============================================
# Guardar dataset limpio en formato Parquet (óptimo para Big Data)
df.write.mode("overwrite").parquet("output/cleaned_data.parquet")

# Guardar estadísticas resumidas
summary = df.groupBy("risk_level").agg(
    count("*").alias("total_personas"),
    round(avg("bmi"), 2).alias("promedio_bmi")
)
summary.write.mode("overwrite").csv("output/summary_statistics.csv", header=True)

# ==============================================
# 6. Finalizar sesión
# ==============================================
spark.stop()

print("✅ Procesamiento batch completado con éxito.")

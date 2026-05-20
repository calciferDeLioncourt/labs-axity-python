# Laboratorio — Ciencia de datos

## Módulo
Ciencia de datos

---

# Objetivo del laboratorio

El objetivo principal de este laboratorio fue construir un pipeline básico de ciencia de datos utilizando herramientas fundamentales del ecosistema Python.

El ejercicio buscó comprender:
- cómo cargar y analizar datos,
- cómo preparar features y targets,
- cómo entrenar un modelo clásico,
- cómo evaluar resultados,
- cómo serializar modelos,
- cómo ejecutar inferencia reutilizando un modelo entrenado.

---

# Objetivos cumplidos

Durante el laboratorio se lograron los siguientes objetivos:

- Manipular datasets utilizando Pandas.
- Realizar análisis exploratorio básico.
- Preparar datos para entrenamiento.
- Separar features y target.
- Dividir datasets en entrenamiento y prueba.
- Entrenar un clasificador utilizando scikit-learn.
- Evaluar precisión mediante accuracy.
- Serializar modelos utilizando joblib.
- Ejecutar inferencia utilizando modelos previamente entrenados.

---

# Arquitectura general

La solución quedó organizada de la siguiente manera:

src/
└── ciencia_datos/
    ├── data/
    │   └── customers.csv
    │
    ├── preprocessing.py
    ├── train_model.py
    ├── inference.py
    │
    └── models/
        └── classifier.joblib

---

# Parte 1 — Dataset CSV

Se creó un dataset simple utilizando información ficticia de clientes.

Columnas utilizadas:
- age
- salary
- purchased

Las primeras dos columnas representaron:
- features,
- variables entrada.

Mientras que purchased representó:
- target,
- variable objetivo,
- clase a predecir.

---

# Parte 2 — Pandas y análisis exploratorio

Posteriormente se cargó el dataset utilizando:

pd.read_csv()

y se realizó análisis exploratorio básico utilizando:
- head()
- info()
- describe()

Esto permitió:
- validar estructura,
- verificar tipos,
- identificar nulls,
- observar estadísticas descriptivas.

---

# Importancia del análisis exploratorio

Uno de los conceptos más importantes aprendidos fue que los problemas de machine learning frecuentemente se originan en:
- datos inconsistentes,
- columnas incorrectas,
- nulls,
- outliers,
- tipos inválidos.

Por esta razón, comprender los datos es una etapa crítica antes de entrenar modelos.

---

# Parte 3 — Features y target

Posteriormente se separaron:
- features (X)
- target (y)

Conceptualmente:

X -> información entrada
y -> respuesta esperada

Esto permitió preparar los datos para entrenamiento supervisado.

---

# Parte 4 — Train/Test Split

Se utilizó train_test_split() para dividir el dataset en:
- entrenamiento,
- evaluación.

Esto permitió evitar evaluar el modelo utilizando los mismos datos con los que fue entrenado.

---

# Parte 5 — Logistic Regression

Se entrenó un clasificador utilizando LogisticRegression de scikit-learn.

El modelo aprendió relaciones entre:
- edad,
- salario,
- probabilidad de compra.

Conceptualmente:

Past Examples -> Learn Pattern -> Predict Future

---

# Entrenamiento del modelo

El entrenamiento se realizó mediante:

model.fit(X, y)

Durante este proceso el algoritmo ajustó parámetros internos para encontrar patrones estadísticos presentes en los datos.

---

# Parte 6 — Evaluación del modelo

Posteriormente se utilizó accuracy_score() para medir precisión.

Accuracy representó:

predicciones correctas / total predicciones

Esto permitió verificar si el modelo realmente aprendió patrones útiles.

---

# Parte 7 — Serialización con joblib

Una vez entrenado, el modelo fue guardado utilizando:

joblib.dump()

Esto permitió serializar el modelo y reutilizarlo posteriormente sin necesidad de reentrenar.

Conceptualmente:

Trained Model -> File

---

# Parte 8 — Inferencia

Finalmente se implementó inferencia básica utilizando:

joblib.load()

El modelo previamente entrenado fue cargado desde disco y utilizado para predecir comportamiento de nuevos clientes.

Conceptualmente:

Load Model -> Predict New Data

---

# Consistencia de features

Durante la inferencia apareció un warning relacionado con feature names.

Esto permitió comprender la importancia de mantener consistencia entre:
- entrenamiento,
- inferencia.

Inicialmente se utilizó:
- NumPy array,

pero posteriormente se migró a:
- Pandas DataFrame,

para preservar nombres de columnas y evitar inconsistencias.

---

# NumPy y Pandas

Aunque NumPy dejó de utilizarse explícitamente en inferencia, se comprendió que:
- Pandas internamente utiliza NumPy,
- scikit-learn trabaja principalmente sobre arrays NumPy.

---

# Conceptos aprendidos

Durante el laboratorio se consolidaron conocimientos importantes:

- Pandas
- NumPy
- scikit-learn
- LogisticRegression
- machine learning supervisado
- clasificación
- features
- target
- train/test split
- accuracy
- serialización modelos
- inferencia
- exploratory data analysis
- preprocessing
- joblib

---

# Flujo completo del pipeline

El pipeline completo implementado fue:

CSV -> Cleaning -> Features -> Training -> Save Model -> Inference

Esto representó un flujo simplificado pero realista de machine learning clásico.

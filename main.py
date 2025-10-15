import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

plt.style.use('ggplot')
sns.set_style("whitegrid")

def generar_augmented_dataset(
    path_csv,
    numero_generados=460,
    maxima_desviacion=0.05,
    output_csv="dataset_aumentado.csv",
):
    df = pd.read_csv(path_csv)
    df.columns = df.columns.str.strip()
    id_inicio = df["id"].max() + 1

    aumentados = df.sample(n=numero_generados, replace=True).copy()
    aumentados["precio_log"] = np.log(aumentados["precio"])
    aumentados["precio_log"] = aumentados["precio_log"] + np.random.normal(
        0, maxima_desviacion, size=numero_generados
    )
    aumentados["precio"] = np.exp(aumentados["precio_log"]).round(2)
    aumentados["nombre"] = aumentados["nombre"] + "_aug"
    aumentados["id"] = range(id_inicio, id_inicio + numero_generados)

    df_aumentados = pd.concat([df, aumentados], ignore_index=True)
    df_aumentados.to_csv(output_csv, index=False)
    print(f"Original: {len(df)} filas, Aumentado: {len(df_aumentados)} filas")
    return df_aumentados

df_final = generar_augmented_dataset(
    "dataset_preparado_ml.csv",
    numero_generados=500,
    output_csv="dataset_aumentado_500.csv"
)

df=df_final

df.head()

df.info()

print(df.describe())

print(df.isnull().sum())

print(df.dtypes)

df['origen'].unique()
df['categoria'].unique()

le_origen=LabelEncoder()
df['origen_encoded']=le_origen.fit_transform(df['origen'])

le_categoria=LabelEncoder()
df['categoria_encoded']=le_categoria.fit_transform(df['categoria'])

x=df[['categoria_encoded','origen_encoded','nombre_length','precio_log']]
y=df['precio']

print(f"X shape: {x.shape}")
print(f"y shape: {y.shape}")

x_train, x_test, y_train, y_test = train_test_split(x,y,test_size=0.2, random_state=42)

print(f"Entrenamiento: {x_train.shape[0]} muestras")
print(f"Prueba: {x_test.shape[0]} muestras")

modelo=LinearRegression()

modelo.fit(x_train,y_train)

print("\nCoeficientes del Modelo")
print(f"Intercepto: {modelo.intercept_:.2f}")
print("Coeficientes:")
for i, coef in enumerate(modelo.coef_):
    print(f"  {x.columns[i]}: {coef:.4f}")

y_pred=modelo.predict(x_test)

print("Predicciones completadas!")
print(f"Primeras 5 predicciones: {y_pred[:5]}")
print(f"Primeros 5 valores reales: {y_test.iloc[:5].tolist()}")

mse=mean_squared_error(y_test,y_pred)

rmse=np.sqrt(mse)

r2=r2_score(y_test,y_pred)

print(f"MSE (Error Cuadratico Medio): {mse:.2f}")
print(f"RMSE (Raiz del Error Cuadratico): {rmse:.2f}")
print(f"R² (Coeficiente de Determinacion): {r2:.4f}")

# Interpretacion
print(f"\nINTERPRETACION:")
print(f"El modelo explica el {r2*100:.1f}% de la variabilidad en las ventas")

if r2 > 0.8:
    print("EXCELENTE: El modelo es muy bueno!")
elif r2 > 0.6:
    print("BUENO: El modelo es aceptable")
elif r2 > 0.4:
    print("REGULAR: El modelo necesita mejoras")
else:
    print("MALO: El modelo no es confiable")

# Hacer una prediccion nueva
print("\nPrediccion Nueva")
print("¿Cual seria el precio de un producto de categoria Tech (0) del origen CSV (0)?")

nueva_prediccion = pd.DataFrame([[0, 0,10,3.5]], 
                               columns=['categoria_encoded', 'origen_encoded','nombre_length','precio_log'])
prediccion_nueva = modelo.predict(nueva_prediccion)
print(f"Precio predicho: ${prediccion_nueva[0]:.2f}")

#



def validate_dataset(df):
    """
    Muestra estadísticas descriptivas y detecta outliers en la columna 'precio'.
    
    Parámetros:
    df : pandas.DataFrame
        Dataset a analizar.
    """
    print("\n=== Estadísticas descriptivas ===")
    print(df.describe())
    for col in ['precio']:
        Q1 = df[col].quantile(0.25)
        Q3 = df[col].quantile(0.75)
        IQR = Q3 - Q1
        outliers = df[(df[col] < Q1 - 1.5*IQR) | (df[col] > Q3 + 1.5*IQR)]
        print(f"\nOutliers detectados en '{col}': {len(outliers)}")
        if len(outliers) > 0:
            print(outliers[[col]])

    print("\nValidación completada.")

plt.figure(figsize=(10,6))
sns.barplot(x='origen', y='precio', data=df, ci=None, palette='Greens_d')
plt.title('Precio Promedio por Origen')
plt.xlabel('Origen')
plt.ylabel('Precio Promedio')
plt.xticks(rotation=45)
plt.grid(axis='y', alpha=0.3)
plt.show()


plt.figure(figsize=(10,6))
plt.scatter(df['categoria_encoded'], df['precio'], alpha=0.7, color='blue')
plt.xlabel('Categoría (codificada)')
plt.ylabel('Precio del Producto')
plt.title('Relación entre Categoría y Precio')
coef = np.polyfit(df['categoria_encoded'], df['precio'], 1)
plt.plot(np.unique(df['categoria_encoded']), np.poly1d(coef)(np.unique(df['categoria_encoded'])), 
         color='red', linewidth=2, label='Tendencia')
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()

plt.figure(figsize=(10,6))
plt.scatter(y_test, y_pred, alpha=0.7, color='green')
min_val = min(min(y_test), min(y_pred))
max_val = max(max(y_test), max(y_pred))
plt.plot([min_val, max_val], [min_val, max_val], 'r--', linewidth=2, label='Predicción Perfecta')
plt.xlabel('Valores Reales (Precio)')
plt.ylabel('Predicciones del Modelo (Precio)')
plt.title('Predicciones del Modelo vs Valores Reales')
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()

residuos = y_test - y_pred
plt.figure(figsize=(10,6))
plt.scatter(y_pred, residuos, alpha=0.7, color='purple')
plt.axhline(y=0, color='red', linestyle='--', linewidth=2, label='Error Cero')
plt.xlabel('Predicciones del Modelo (Precio)')
plt.ylabel('Residuos (Valor Real - Predicción)')
plt.title('Análisis de Residuos del Modelo')
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()


y_train_pred = modelo.predict(x_train)
r2_train = r2_score(y_train, y_train_pred)
rmse_train = np.sqrt(mean_squared_error(y_train, y_train_pred))
diferencia_r2 = r2_train - r2
diferencia_rmse = rmse - rmse_train

print("\n=== DETECCIÓN DE OVERFITTING ===")
print("Métricas en entrenamiento:")
print(f"  R² Entrenamiento: {r2_train:.4f}")
print(f"  RMSE Entrenamiento: {rmse_train:.2f}")
print("\nMétricas en prueba:")
print(f"  R² Prueba: {r2:.4f}")
print(f"  RMSE Prueba: {rmse:.2f}")
print("\nDiferencias:")
print(f"  Diferencia R²: {diferencia_r2:.4f}")
print(f"  Diferencia RMSE: {diferencia_rmse:.2f}")

if diferencia_r2 > 0.1:
    print("OVERFITTING DETECTADO! Recomendación: más datos o reducir complejidad del modelo.")
elif diferencia_r2 > 0.05:
    print("POSIBLE OVERFITTING. Monitorear y considerar regularización.")
else:
    print("NO HAY OVERFITTING. Modelo confiable para producción.")
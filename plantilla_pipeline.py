"""
PLANTILLA PARA PIPELINE INTELIGENTE DE ANÁLISIS DE DATOS
========================================================

INSTRUCCIONES:
- Completa cada sección según las indicaciones
- Investiga las técnicas de data augmentation antes de implementar
- Reutiliza y adapta código de los ejercicios del Día 1 y 2
- Documenta tus decisiones en comentarios
- Ejecuta y valida cada sección antes de continuar

OBJETIVO: Expandir dataset de 40 a 500 registros y crear modelo de regresión lineal
"""

# =============================================================================
# 1. IMPORTACIÓN DE LIBRERÍAS
# =============================================================================

# TODO: Importar todas las librerías necesarias
# Sugerencias: pandas, numpy, matplotlib, seaborn, sklearn
# Revisar imports del DIA2_ETL_ML/clase_practica_regresion_etl.ipynb


# =============================================================================
# 2. FUNCIONES DE EXTRACCIÓN (EXTRACT)
# =============================================================================

def cargar_dataset_base():
    """
    Cargar el dataset consolidado del proyecto integrador
    
    TODO:
    - Cargar datos_consolidados_40_registros.csv
    - Validar que se cargó correctamente
    - Mostrar información básica del dataset
    - Retornar DataFrame
    """
    pass


def validar_estructura_datos(df):
    """
    Validar que el dataset tiene la estructura esperada
    
    TODO:
    - Verificar columnas requeridas: id, nombre, categoria, precio, origen, fecha_registro
    - Verificar tipos de datos
    - Identificar valores nulos o inconsistentes
    - Retornar reporte de validación
    """
    pass


# =============================================================================
# 3. FUNCIONES DE TRANSFORMACIÓN Y EXPANSIÓN (TRANSFORM)
# =============================================================================

def limpiar_datos(df):
    """
    Aplicar limpieza básica al dataset
    
    TODO:
    - Corregir errores conocidos (ej: decimales incorrectos)
    - Estandarizar formatos
    - Manejar valores nulos
    - Retornar DataFrame limpio
    
    PISTA: Revisar código de limpieza del DIA1_ETL_FUNDAMENTALS
    """
    pass


def expandir_dataset_500_registros(df_original):
    """
    FUNCIÓN PRINCIPAL: Expandir dataset de 40 a 500 registros
    
    TODO - INVESTIGAR Y IMPLEMENTAR:
    
    Técnicas sugeridas a investigar:
    1. Generación sintética basada en distribuciones existentes
    2. Interpolación con variaciones controladas
    3. Sampling con ruido estadístico
    4. Preservación de proporciones por categoría
    
    Pasos sugeridos:
    - Analizar distribuciones actuales por categoría
    - Calcular estadísticas base (media, std, rangos)
    - Generar nuevos registros manteniendo coherencia
    - Validar que distribuciones se mantienen similares
    
    IMPORTANTE: Los nuevos datos deben ser realistas y coherentes
    """
    
    # TODO: Implementar tu técnica de data augmentation aquí
    
    # Ejemplo de estructura (DEBES INVESTIGAR E IMPLEMENTAR):
    # 1. Analizar datos existentes
    # 2. Generar datos sintéticos
    # 3. Combinar con originales  
    # 4. Validar coherencia
    
    pass


def crear_variables_derivadas(df):
    """
    Crear nuevas variables para mejorar el modelo
    
    TODO:
    - Crear variables numéricas a partir de categóricas
    - Generar features de fecha (día, mes, días transcurridos)
    - Calcular ratios o métricas derivadas
    - Preparar variables para el modelo ML
    """
    pass


def codificar_variables_categoricas(df):
    """
    Convertir variables categóricas a numéricas para ML
    
    TODO:
    - Aplicar LabelEncoder o One-Hot Encoding
    - Manejar categorías (categoria, origen)
    - Guardar encoders para uso posterior
    - Retornar DataFrame preparado para ML
    
    PISTA: Revisar DIA2_ETL_ML para técnicas de encoding
    """
    pass


# =============================================================================
# 4. FUNCIONES DE VALIDACIÓN Y CALIDAD (VALIDATE)
# =============================================================================

def detectar_outliers(df):
    """
    Identificar valores atípicos en el dataset
    
    TODO:
    - Aplicar métodos estadísticos (IQR, Z-score)
    - Identificar outliers por columna
    - Generar reporte de anomalías
    - Decidir tratamiento de outliers
    """
    pass


def validar_calidad_expansion(df_original, df_expandido):
    """
    Verificar que la expansión mantiene coherencia estadística
    
    TODO:
    - Comparar distribuciones antes y después
    - Verificar que promedios/medianas son similares
    - Validar proporciones por categoría
    - Generar métricas de calidad
    """
    pass


def generar_reporte_calidad(df):
    """
    Crear reporte completo de calidad de datos
    
    TODO:
    - Estadísticas descriptivas
    - Distribución por categorías
    - Valores únicos, nulos, duplicados
    - Rangos y outliers
    """
    pass


# =============================================================================
# 5. FUNCIONES DE MODELADO ML (LOAD + MODEL)
# =============================================================================

def preparar_datos_ml(df):
    """
    Preparar dataset final para machine learning
    
    TODO:
    - Seleccionar variables predictoras (X) y objetivo (y)
    - Dividir en train/test (70/30 o 80/20)
    - Aplicar scaling si es necesario
    - Retornar X_train, X_test, y_train, y_test
    
    VARIABLE OBJETIVO SUGERIDA: precio
    VARIABLES PREDICTORAS: categoria_encoded, origen_encoded, otras derivadas
    """
    pass


def entrenar_modelo_regresion(X_train, y_train):
    """
    Entrenar modelo de regresión lineal
    
    TODO:
    - Crear instancia de LinearRegression
    - Entrenar con datos de training
    - Retornar modelo entrenado
    
    PISTA: Revisar DIA2_ETL_ML/clase_practica_regresion_etl.ipynb
    """
    pass


def evaluar_modelo(modelo, X_train, X_test, y_train, y_test):
    """
    Evaluar rendimiento del modelo
    
    TODO:
    - Generar predicciones para train y test
    - Calcular métricas: R², RMSE, MAE
    - Comparar rendimiento train vs test
    - Detectar overfitting/underfitting
    - Retornar diccionario con métricas
    """
    pass


# =============================================================================
# 6. FUNCIONES DE VISUALIZACIÓN
# =============================================================================

def graficar_distribucion_datos(df):
    """
    Crear visualizaciones de distribución de datos
    
    TODO:
    - Histogramas de variables numéricas
    - Gráficos de barras para categóricas
    - Boxplots para detectar outliers
    - Correlaciones entre variables
    """
    pass


def graficar_resultados_modelo(y_test, y_pred, metricas):
    """
    Visualizar resultados del modelo de regresión
    
    TODO:
    - Scatter plot: valores reales vs predichos
    - Gráfico de residuos
    - Distribución de errores
    - Métricas en texto
    """
    pass


def crear_dashboard_completo(df_original, df_expandido, modelo, metricas):
    """
    Crear visualización completa del proyecto
    
    TODO:
    - Comparación antes/después de expansión
    - Resultados del modelo
    - Insights principales
    - Conclusiones de negocio
    """
    pass


# =============================================================================
# 7. PIPELINE PRINCIPAL
# =============================================================================

def pipeline_inteligente():
    """
    FUNCIÓN PRINCIPAL: Ejecutar todo el pipeline ETL + ML
    
    Este es el flujo principal que orquesta todo el proceso
    """
    
    print("="*60)
    print("INICIANDO PIPELINE INTELIGENTE DE ANÁLISIS DE DATOS")
    print("="*60)
    
    # PASO 1: EXTRACT - Cargar datos base
    print("\n1. EXTRAYENDO datos base...")
    # TODO: Llamar función cargar_dataset_base()
    
    
    # PASO 2: VALIDATE - Validar estructura
    print("\n2. VALIDANDO estructura de datos...")
    # TODO: Llamar función validar_estructura_datos()
    
    
    # PASO 3: TRANSFORM - Limpiar datos
    print("\n3. LIMPIANDO datos...")
    # TODO: Llamar función limpiar_datos()
    
    
    # PASO 4: EXPAND - Expandir a 500 registros
    print("\n4. EXPANDIENDO dataset a 500 registros...")
    # TODO: Llamar función expandir_dataset_500_registros()
    
    
    # PASO 5: TRANSFORM - Crear variables derivadas
    print("\n5. CREANDO variables derivadas...")
    # TODO: Llamar función crear_variables_derivadas()
    
    
    # PASO 6: ENCODE - Codificar variables categóricas
    print("\n6. CODIFICANDO variables categóricas...")
    # TODO: Llamar función codificar_variables_categoricas()
    
    
    # PASO 7: VALIDATE - Validar calidad de expansión
    print("\n7. VALIDANDO calidad de expansión...")
    # TODO: Llamar función validar_calidad_expansion()
    
    
    # PASO 8: DETECT - Detectar outliers
    print("\n8. DETECTANDO outliers...")
    # TODO: Llamar función detectar_outliers()
    
    
    # PASO 9: PREPARE - Preparar datos para ML
    print("\n9. PREPARANDO datos para Machine Learning...")
    # TODO: Llamar función preparar_datos_ml()
    
    
    # PASO 10: TRAIN - Entrenar modelo
    print("\n10. ENTRENANDO modelo de regresión...")
    # TODO: Llamar función entrenar_modelo_regresion()
    
    
    # PASO 11: EVALUATE - Evaluar modelo
    print("\n11. EVALUANDO rendimiento del modelo...")
    # TODO: Llamar función evaluar_modelo()
    
    
    # PASO 12: VISUALIZE - Crear gráficas
    print("\n12. GENERANDO visualizaciones...")
    # TODO: Llamar funciones de graficación
    
    
    # PASO 13: SAVE - Guardar resultados
    print("\n13. GUARDANDO resultados...")
    # TODO: Exportar dataset expandido y resultados
    
    
    # PASO 14: REPORT - Generar reporte final
    print("\n14. GENERANDO reporte final...")
    # TODO: Crear reporte con conclusiones
    
    
    print("\n" + "="*60)
    print("PIPELINE COMPLETADO EXITOSAMENTE")
    print("="*60)
    
    # TODO: Retornar objetos importantes para análisis posterior


# =============================================================================
# 8. EJECUCIÓN AUTOMÁTICA
# =============================================================================

if __name__ == "__main__":
    """
    Punto de entrada del programa
    Ejecuta automáticamente cuando se corre el script
    """
    
    # TODO: Ejecutar pipeline principal
    # resultados = pipeline_inteligente()
    
    # TODO: Opcional - Análisis adicional o interactivo
    
    print("\nScript ejecutado completamente.")
    print("Revisa los archivos generados y las visualizaciones.")


# =============================================================================
# NOTAS IMPORTANTES PARA EL ESTUDIANTE:
# =============================================================================

"""
RECORDATORIOS:

1. INVESTIGA ANTES DE PROGRAMAR:
   - Busca técnicas de data augmentation en Python
   - Revisa ejemplos de generación de datos sintéticos
   - Entiende los conceptos antes de implementar

2. REUTILIZA CÓDIGO EXISTENTE:
   - DIA1_ETL_FUNDAMENTALS: funciones de extracción y limpieza
   - DIA2_ETL_ML: regresión lineal y evaluación
   - Proyecto integrador: estructura y lógica

3. VALIDA CONSTANTEMENTE:
   - Verifica que cada paso funciona antes del siguiente
   - Comprueba que los datos expandidos tienen sentido
   - Asegúrate que el modelo converge y tiene métricas razonables

4. DOCUMENTA TU PROCESO:
   - Explica por qué elegiste tu técnica de expansión
   - Justifica tus decisiones técnicas
   - Interpreta los resultados del modelo

5. ENFÓCATE EN EL NEGOCIO:
   - ¿Qué valor aporta tu modelo?
   - ¿Qué insights descubriste?
   - ¿Cómo puede usarse para tomar decisiones?

¡ÉXITO EN TU PROYECTO!
"""
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
import graphviz
from sklearn.model_selection import GridSearchCV
# import warnings
# warnings.filterwarnings("ignore")
# Modelos a probar
from sklearn.tree import DecisionTreeRegressor, export_graphviz
from sklearn.linear_model import Ridge, LinearRegression

# parametros
seed = 2025
np.random.seed(seed)


df = pd.read_excel('CleanData.xlsx')
print(df.shape)
X = df.drop(['precio', 'link', 'nombre', 'Familia de procesador', 'Procesador', 'Aux', 'Tarjeta de Video'], axis=1)
y = df['precio']

# Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=seed)

# Procesaminto de los datos
columnas_categoricas = ['ProcesadorH', 'Tarjeta de VideoH', 'Sistema Operativo', 'Resolucion de la Pantalla', 'Idioma del Teclado']

preprocesador = ColumnTransformer(
    transformers=[
        ('cat', OneHotEncoder(drop='first'), columnas_categoricas)
    ],
    remainder='passthrough'
)


print(f"\n====== Modelo: Árbol de Regresión ======")
for depth in [10, 15, 20, 55]:
    print(f"\n==> Profundidad: {depth}")
    modelo = Pipeline(steps=[('preprocesamiento', preprocesador),('clasificador', DecisionTreeRegressor(max_depth=depth))])
    modelo.fit(X_train, y_train)
    accuracy = modelo.score(X_test, y_test)
    print(f'Precisión en test: {accuracy:.3f}')



print(f"\n====== Modelo: Regresión Lineal ======")
modelo = Pipeline(steps=[('preprocesamiento', preprocesador),('clasificador', LinearRegression())])
modelo.fit(X_train, y_train)
print(modelo['clasificador'].coef_)
accuracy = modelo.score(X_test, y_test)
print(f'Precisión en test: {accuracy:.3f}')


print(f"\n====== Modelo: Regresión Ridge ======")
for alpha in [0.25, 0.75, 1., 1.25, 2]:
    print(f"\n==> Alpha: {alpha}")
    modelo = Pipeline(steps=[('preprocesamiento', preprocesador),('clasificador', Ridge(alpha=alpha))])
    modelo.fit(X_train, y_train)
    accuracy = modelo.score(X_test, y_test)
    print(f'Precisión en test: {accuracy:.3f}')


# print(X_train.columns)
print('***'*50)
print(f"\n====== Cotización ======")
mejor_modelo = Pipeline(steps=[('preprocesamiento', preprocesador),('clasificador', LinearRegression())])
mejor_modelo.fit(X_train, y_train)
cotizacion = {
    'RAM': 16,
    'eMMC': 0, 
    'SSD': 512, 
    'HDD': 0, 
    'Sistema Operativo': 'Windows 11',
    'Resolucion de la Pantalla': '1920x1080', 
    'Idioma del Teclado': 'Español', 
    'Display': 15.6, 
    'Touch': False,
    'ProcesadorH': 'Intel Core 3', 
    'Tarjeta de VideoH': 'ND'
}
print(cotizacion)
# Crear un DataFrame con una sola fila a partir del diccionario
cotizacion_df = pd.DataFrame([cotizacion])

# Asegurarse de que el orden de columnas sea el mismo que X_train
cotizacion_df = cotizacion_df[X_train.columns]

# Predecir con el mejor modelo
prediccion = mejor_modelo.predict(cotizacion_df)

print(f'Precio estimado: {prediccion[0]:.2f}')

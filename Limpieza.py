import pandas as pd
import re
import numpy as np

t = pd.read_csv("laptopsCiberPuerta.csv")
t = t.fillna("")
t = t.replace(":", "", regex=True)
t = t.replace("", np.nan)

t['Procesador'] = np.nan
t['RAM'] = np.nan
t['SSD'] = np.nan

print(t.isna().sum())

t[['Modelo del procesador', 'Modelo del Procesador','Procesador']] = t[['Modelo del procesador', 'Modelo del Procesador','Procesador']].ffill(axis=1)
t[['Memoria RAM', 'Memoria interna', 'RAM']] = t[['Memoria RAM', 'Memoria interna', 'RAM']].ffill(axis=1)
t[['Almacenamiento SSD', 'Capacidad total SSD', 'Capacidad total de SSD' ,'SSD']] = t[['Almacenamiento SSD', 'Capacidad total SSD', 'Capacidad total de SSD' ,'SSD']].ffill(axis=1)

print(t.columns)
ctable = t[['nombre', 'Familia de procesador', 'Procesador', 'RAM', 'eMMC', 'SSD', 'HDD', 'Tarjeta de Video',
                 'Sistema Operativo', 'precio', 'link', 'Resolucion de la Pantalla', 'Idioma del Teclado']]



ctable['Display'] = ctable['nombre'].str.extract('(\d+\.*\d+")', expand=False)
ctable['Touch'] = ctable['nombre'].str.contains('Táctil')
chipIdx = ctable[ctable['nombre'].str.contains('Apple')].index
ctable.loc[chipIdx, 'Familia de procesador'] = 'Chip'
ctable.loc[chipIdx, 'Sistema Operativo'] = 'iOS'
ctable.loc[ctable[ctable['Sistema Operativo'].isna()].index, 'Sistema Operativo'] = "Windows 11"
ctable.loc[ctable[ctable['Idioma del Teclado'].isna()].index, 'Idioma del Teclado'] = "Español"
ctable['Resolucion de la Pantalla']= ctable['Resolucion de la Pantalla'].str.extract('(\d+x\d+)', expand=False)

ctable['Display'] = ctable['Display'].str.replace('"','')


for col_name in ['RAM', 'eMMC', 'SSD', 'HDD']:
    ctable[col_name] = ctable[col_name].str.replace("TB","000")
    ctable[col_name] = ctable[col_name].str.replace("GB","")
    ctable[col_name] = ctable[col_name].str.replace(".","")
    ctable[col_name] = ctable[col_name].fillna('0')

ctable['Tarjeta de Video'] = ctable['Tarjeta de Video'].fillna('N/A')
ctable['Resolucion de la Pantalla'] = ctable['Resolucion de la Pantalla'].fillna('N/A')

print(ctable.head())

print(ctable.isna().sum())
ctable.to_excel('CleanData.xlsx', sheet_name='DB', index=False)
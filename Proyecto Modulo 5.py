# Lección 1: ANÁLISIS EXPLORATORIO DE DATOS

import pandas as pd

data = {
    'Fecha_Compra': [
        '2024-01-05', '2024-01-12', '2024-01-20', '2024-02-03', '2024-02-14',
        '2024-02-28', '2024-03-07', '2024-03-15', '2024-03-22', '2024-04-01',
        '2024-04-10', '2024-04-18', '2024-05-02', '2024-05-11', '2024-05-20',
        '2024-06-03', '2024-06-14', '2024-06-22', '2024-07-05', '2024-07-18'
    ],
    'Compras': [
        'pantalón', 'camisa', 'vestido', 'botas', 'collar',
        'remera', 'campera', 'sandalias', 'gorra', 'cinturón',
        'bufanda', 'pulsera', 'zapatillas', 'shorts', 'sombrero',
        'campera', 'cartera', 'botas', 'vestido', 'cinturón'
    ],
    'Categoria': [
        'Vestuario', 'Vestuario', 'Vestuario', 'Calzado', 'Accesorios',
        'Vestuario', 'Vestuario', 'Calzado', 'Accesorios', 'Accesorios',
        'Vestuario', 'Accesorios', 'Calzado', 'Vestuario', 'Accesorios',
        'Vestuario', 'Accesorios', 'Calzado', 'Vestuario', 'Accesorios'
    ],
    'Visitas': [
         1, 2, 3, 5, 1,
         4, 2, 6, 1, 3,
         7, 2, 4, 1, 5,
         3, 2, 8, 1, 4
    ],
    'Montos': [
        30000, 45000, 54000, 85000, 15000,
        20000, 200000, 40000, 12000, 18000,
        10000, 22000, 75000, 17000, 14000,
        90000, 38000, 88000, 61000, 20000
    ],
    'Devolucion': [
        True,  False, False, True,  False,
        True,  False, True,  False, False,
        True,  False, False, True,  False,
        False, True,  False, True,  False
    ],
    'Metodo_Pago': [
        'Tarjeta', 'Débito', 'Transferencia', 'Tarjeta', 'Billetera Digital',
        'Débito',  'Tarjeta', 'Transferencia', 'Débito', 'Tarjeta',
        'Billetera Digital', 'Tarjeta', 'Débito', 'Transferencia', 'Tarjeta',
        'Débito', 'Billetera Digital', 'Tarjeta', 'Transferencia', 'Débito'
    ],
    'Edad_Cliente': [
        25, 34, 28, 45, 19,
        52, 31, 27, 60, 22,
        38, 41, 29, 55, 33,
        48, 21, 36, 63, 44
    ],
    'Region': [
        'Buenos Aires', 'Córdoba',      'Rosario',      'Buenos Aires', 'Mendoza',
        'Córdoba',      'Buenos Aires', 'Rosario',      'Mendoza',      'Buenos Aires',
        'Córdoba',      'Buenos Aires', 'Rosario',      'Córdoba',      'Buenos Aires',
        'Mendoza',      'Rosario',      'Buenos Aires', 'Córdoba',      'Mendoza'
    ],
    'Reseñas': [
        'estupendo lugar para compras', 'cumple con mis expectativas',
        'buena experiencia de compra',  'excelente atención',
        'muy buena calidad',            'precio justo',
        'rápida entrega',               'producto tal cual foto',
        'conforme con la compra',       'recomendable',
        'volveré a comprar',            'muy satisfecha',
        'llegó antes de lo esperado',   'buena relación precio calidad',
        'todo perfecto',                'superó mis expectativas',
        'producto de calidad',          'atención al cliente excelente',
        'sin problemas',                'muy buena experiencia'
    ]
}

df = pd.DataFrame(data)

# Convertir fecha a tipo fecha real
df['Fecha_Compra'] = pd.to_datetime(df['Fecha_Compra'])

print("=== DATASET ComercioYA ===")
print(df.to_string())

print("\n=== FORMA DEL DATASET ===")
print(f"{df.shape[0]} filas x {df.shape[1]} columnas")

print("\n=== TIPOS DE VARIABLES ===")
print(df.dtypes)

print("\n=== Variables NUMÉRICAS ===")
print(df.select_dtypes(include='number').columns.tolist())

print("\n=== Variables CATEGÓRICAS ===")
print(df.select_dtypes(exclude='number').columns.tolist())

print("\n=== VALORES FALTANTES ===")
print(df.isnull().sum())

print("\n=== ESTADÍSTICAS INICIALES ===")
print(df.describe())

# ══════════════════════════════════════
# Lección 2: CONCEPTOS BÁSICOS DE ESTADÍSTICA DESCRIPTIVA
# ══════════════════════════════════════
# Calcular media, mediana, moda, varianza, desviación estándar

print("=== MEDIA ===")
print(df['Montos'].mean())       # promedio de ventas
print(df['Visitas'].mean())      # promedio de visitas
print(df['Edad_Cliente'].mean()) # edad promedio del cliente

print("\n=== MEDIANA ===")
print(df['Montos'].median())
print(df['Visitas'].median())

print("\n=== MODA ===")
print(df['Compras'].mode()[0])    # producto más vendido
print(df['Region'].mode()[0])     # región que más compra
print(df['Metodo_Pago'].mode()[0])# método de pago más usado

print("\n=== VARIANZA ===")
print(df['Montos'].var())         # qué tanto varían los montos
print(df['Edad_Cliente'].var())

print("\n=== DESVIACIÓN ESTÁNDAR ===")
print(df['Montos'].std())
print(df['Edad_Cliente'].std())

# Determinar cuartiles y percentiles

print("=== CUARTILES ===")
print(df['Montos'].quantile(0.25))  # Q1
print(df['Montos'].quantile(0.50))  # Q2
print(df['Montos'].quantile(0.75))  # Q3

print("\n=== PERCENTILES ===")
print(df['Montos'].quantile(0.10))  # 10% de clientes
print(df['Montos'].quantile(0.90))  # 90% de clientes


# Generar histogramas y boxplots

# Histograma
import matplotlib.pyplot as plt

plt.figure(figsize=(8,4))
plt.hist(df['Montos'], bins=5, color='steelblue', edgecolor='white')
plt.title('Distribución de Montos - ComercioYA')
plt.xlabel('Montos ($)')
plt.ylabel('Cantidad de clientes')
plt.show()

# Boxplots

plt.figure(figsize=(8,4))
plt.boxplot(df['Montos'])
plt.title('Boxplot de Montos - ComercioYA')
plt.ylabel('Montos ($)')
plt.show()


# Identificar valores atípicos y documentar su impacto

Q1 = df['Montos'].quantile(0.25)
Q3 = df['Montos'].quantile(0.75)
IQR = Q3 - Q1

limite_inferior = Q1 - 1.5 * IQR
limite_superior = Q3 + 1.5 * IQR

atipicos = df[(df['Montos'] < limite_inferior) | 
              (df['Montos'] > limite_superior)]

print("=== VALORES ATÍPICOS ===")
print(atipicos[['Compras', 'Montos', 'Region']])


# Documentar su impacto

print("\n=== IMPACTO EN LA MEDIA ===")
print("Media CON atípico:")
print(df['Montos'].mean())
print("Media SIN atípico:")
print(df[df['Montos'] <= limite_superior]['Montos'].mean())

# Conclusión → Ese único cliente de $200.000 sube el promedio $8.016 hacia arriba. La media real del negocio es $39.684 no $47.700

print("\n=== IMPACTO EN EL MÁXIMO ===")
print("Monto máximo:")
print(df['Montos'].max())

# Conclusión → El valor más alto del dataset es ese cliente atípico, muy lejos del resto

print("\n=== TOTAL DE ATÍPICOS ===")
print(f"Se encontró {len(atipicos)} valor atípico en el dataset")

# Conclusión → Solo 1 de 20 clientes tiene comportamiento anormal de compra
# Recomendación para ComercioYA 👇
# #Usar la mediana ($34.000) en vez de la media para tomar decisiones, ya que la media está distorsionada por ese cliente atípico

# ══════════════════════════════════════
# Lección 3: CORRELACIÓN
# ══════════════════════════════════════

# Construir scatterplots y matrices de correlación

plt.figure(figsize=(8,4))
plt.scatter(df['Visitas'], df['Montos'], color='steelblue')
plt.title('Relación entre Visitas y Montos - ComercioYA')
plt.xlabel('Visitas')
plt.ylabel('Montos ($)')
plt.show()

# Conclusión para documentar:
# El gráfico de dispersión no presenta una tendencia clara ni patrón definido.
# Los puntos aparecen distribuidos de forma aleatoria.
# Esto indica ausencia de relación lineal entre la cantidad de visitas y el monto gastado.
# Las visitas al sitio web no determinan cuánto gasta un cliente. ComercioYA debería buscar otras estrategias además de aumentar las visitas.

# Matrices de correlación

print("=== MATRIZ DE CORRELACIÓN ===")
print(df[['Visitas', 'Montos', 'Edad_Cliente']].corr())

# Las variables numéricas (Visitas, Montos, Edad_Cliente)
# No presentan correlaciones fuertes entre sí.
# El comportamiento de compra de los clientes 
# No depende de ninguna de estas variables.

# Calcular el coeficiente de Pearson (R)

from scipy.stats import pearsonr

r, p = pearsonr(df['Visitas'], df['Montos'])

print("=== COEFICIENTE DE PEARSON ===")
print("Visitas vs Montos:")
print("R =", round(r, 2))
print("P =", round(p, 2))

# Conclusión: Se calculó el coeficiente de correlación de Pearson entre las variables Visitas y Montos.
#  El resultado fue R = 0.06, lo que indica una correlación prácticamente inexistente. Además, el p-valor obtenido (0.82) es
#  mayor a 0.05, por lo que la relación no es estadísticamente significativa. En consecuencia, la frecuencia de visitas de los clientes no influye en el monto gastado.


# Detectar correlaciones espurias y justificar
# No se detecta correlación significativa entre Visitas y Montos (R ≈ 0).
# Por lo tanto, no existe evidencia de una correlación espuria,
# ya que no hay asociación estadística que pueda interpretarse erróneamente como causal.


# ══════════════════════════════════════
# Lección 4: REGRESIONES LINEALES
# ══════════════════════════════════════

# Aplicar modelos con statsmodels

# Regresión simple

import statsmodels.api as sm

X = sm.add_constant(df['Visitas'])
y = df['Montos']
modelo = sm.OLS(y, X).fit()
print(modelo.summary())

# El modelo de regresión simple muestra que las Visitas NO son un buen predictor de los Montos
# R² = 0.003 indica que el modelo explica solo el 0.3% de la variación en los montos


# Regresión múltiple

# Dos variables independientes
X_multi = sm.add_constant(df[['Visitas', 'Edad_Cliente']])

# Variable dependiente (igual que antes)
y = df['Montos']

# Crear y ajustar el modelo múltiple
modelo_multi = sm.OLS(y, X_multi).fit()
print(modelo_multi.summary())


# La regresión múltiple (Visitas + Edad_Cliente) tampoco mejora la predicción de Montos
# R² = 0.005, ambas variables tienen P > 0.05
# Ninguna variable es significativa

# Calcular R², MSE, MAE

# ¿Qué son R², MSE y MAE?
# Son 3 formas de medir qué tan bien o mal predice el modelo

# R²  → qué % de los datos explica el modelo
# MAE → error promedio simple
# MSE → error promedio pero penaliza más los errores grandes

from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Predicciones del modelo simple
predicciones = modelo.predict(X)

print("MAE:", mean_absolute_error(y, predicciones))
print("MSE:", mean_squared_error(y, predicciones))
print("R2:", r2_score(y, predicciones))


# Conclusión MAE = $31.523 
# → el modelo se equivoca $31.523 por cliente en promedio

# MSE = 1.911.899.402
# → muy alto por el cliente atípico de $200.000

# R² = 0.003
# → las visitas NO explican los montos de ComercioYA


# Evaluar significancia de predictores

print("=== SIGNIFICANCIA DE PREDICTORES ===")
print("Visitas  P =", round(modelo.pvalues['Visitas'], 3))
print("Edad     P =", round(modelo_multi.pvalues['Edad_Cliente'], 3))

# Conclusión
# Visitas P = 0.816 → NO es significativa
# Edad    P = 0.841 → NO es significativa
# Ninguna variable predice bien los Montos

# Interpretar coeficientes e inferencias básicas

# const = 43.840 
# → Si un cliente visita 0 veces el monto base sería $43.840

# Visitas = 1.188 
# → Por cada visita extra el monto sube $1.188

print("=== COEFICIENTES DEL MODELO ===")
print("Intercepto (base):")
print(round(modelo.params['const'], 2))
print("Coeficiente Visitas:")
print(round(modelo.params['Visitas'], 2))

# Conclusión
# const = $43.840 → monto base sin visitas
# Visitas = $1.188 → sube $1.188 por cada visita
# Como P = 0.816 este coeficiente no es confiable para predecir

# Visualizar la regresión con Seaborn

import seaborn as sns

plt.figure(figsize=(8,4))
sns.regplot(x='Visitas', y='Montos', data=df, color='steelblue')
plt.title('Regresión Lineal - Visitas vs Montos')
plt.xlabel('Visitas')
plt.ylabel('Montos ($)')
plt.show()

# ══════════════════════════════════════
# Lección 5: ANÁLISIS VISUAL DE DATOS
# ══════════════════════════════════════

# Crear gráficos de tipo pairplot, violinplot, jointplot y heatmap

sns.pairplot(df[['Visitas', 'Montos', 'Edad_Cliente']], 
             diag_kind='hist',
             plot_kws={'color': 'steelblue'},
             diag_kws={'color': 'steelblue'})

plt.suptitle('Pairplot - ComercioYA', y=1.02)
plt.show()

plt.figure(figsize=(8,4))
sns.violinplot(x='Categoria', y='Montos', 
               data=df, palette='pastel')
plt.title('Distribución de Montos por Categoría')
plt.xlabel('Categoría')
plt.ylabel('Montos ($)')
plt.show()

sns.jointplot(x='Visitas', y='Montos', 
              data=df, kind='scatter',
              color='steelblue')
plt.show()

plt.figure(figsize=(8,4))
sns.heatmap(df[['Visitas','Montos','Edad_Cliente']].corr(), 
            annot=True, cmap='coolwarm')
plt.title('Mapa de Correlación - ComercioYA')
plt.show()


# Construir visualizaciones que combinen múltiples variables

plt.figure(figsize=(10,5))
sns.scatterplot(x='Visitas', y='Montos', 
                hue='Categoria',
                size='Edad_Cliente',
                data=df,
                palette='Set2')
plt.title('Visitas vs Montos por Categoría y Edad')
plt.show()

# Ajustar parámetros de estilo, colores, tamaños

sns.set_style('whitegrid')
sns.set_palette('Set2')

plt.figure(figsize=(10,6))
sns.boxplot(x='Categoria', y='Montos',
            data=df,
            palette='Set2',
            width=0.5)

plt.title('Montos por Categoría - ComercioYA', 
          fontsize=16, fontweight='bold')
plt.xlabel('Categoría', fontsize=12)
plt.ylabel('Montos ($)', fontsize=12)
plt.xticks(fontsize=11)
plt.yticks(fontsize=11)
plt.show()

# Utilizar FacetGrid para segmentar por categorías

g = sns.FacetGrid(df, col='Categoria', height=4)
g.map(sns.histplot, 'Montos', color='steelblue')
g.set_titles('{col_name}')
plt.show()

# Documentar insights visuales

# PAIRPLOT
# No hay correlación entre Visitas, 
# Montos y Edad_Cliente
# Los puntos están dispersos sin patrón

# VIOLINPLOT
# Vestuario tiene montos más variados
# Accesorios tiene montos más bajos
# Calzado tiene montos concentrados

# JOINTPLOT
# Confirma que Visitas no predice Montos
# El atípico $200.000 se ve claramente

# HEATMAP
# Ninguna variable tiene correlación fuerte
# Todos los valores cercanos a 0

# FACETGRID
# Vestuario → montos más altos hasta $200.000
# Calzado   → montos medios entre $50.000 y $90.000
# Accesorios → montos bajos entre $10.000 y $40.000

# RECOMENDACIÓN PARA COMERCIOYA
# Vestuario genera más ingresos
# Se recomienda invertir más en 
# marketing de esa categoría

# ══════════════════════════════════════
# Lección 6: LIBRERÍA MATPLOTLIB
# ══════════════════════════════════════

# Crear figuras y subplots

fig, axes = plt.subplots(2, 2, figsize=(12, 8))

# Personalizar títulos, etiquetas, leyendas, ticks

fig.suptitle('Dashboard ComercioYA', fontsize=18, fontweight='bold')

# Gráfico 1 → histograma
axes[0,0].hist(df['Montos'], bins=5, color='steelblue', edgecolor='white')
axes[0,0].set_title('Distribución de Montos', fontsize=12, fontweight='bold')
axes[0,0].set_xlabel('Montos ($)', fontsize=10)
axes[0,0].set_ylabel('Clientes', fontsize=10)
axes[0,0].tick_params(labelsize=9)

# Gráfico 2 → boxplot
axes[0,1].boxplot(df['Montos'])
axes[0,1].set_title('Boxplot de Montos', fontsize=12, fontweight='bold')
axes[0,1].set_ylabel('Montos ($)', fontsize=10)
axes[0,1].tick_params(labelsize=9)

# Gráfico 3 → scatter
axes[1,0].scatter(df['Visitas'], df['Montos'], color='steelblue', label='Clientes')
axes[1,0].set_title('Visitas vs Montos', fontsize=12, fontweight='bold')
axes[1,0].set_xlabel('Visitas', fontsize=10)
axes[1,0].set_ylabel('Montos ($)', fontsize=10)
axes[1,0].legend(fontsize=9)
axes[1,0].tick_params(labelsize=9)

# Gráfico 4 → barras
categoria_montos = df.groupby('Categoria')['Montos'].mean()
axes[1,1].bar(categoria_montos.index, categoria_montos.values,
              color=['steelblue','coral','green'], label='Promedio')
axes[1,1].set_title('Monto Promedio por Categoría', fontsize=12, fontweight='bold')
axes[1,1].set_xlabel('Categoría', fontsize=10)
axes[1,1].set_ylabel('Monto Promedio ($)', fontsize=10)
axes[1,1].legend(fontsize=9)
axes[1,1].tick_params(labelsize=9)


# Usar anotaciones, límites y formatos de archivo

# Anotación → flecha que señala el atípico
axes[0,0].annotate('Valor atípico $200.000',
                    xy=(187500, 1),
                    xytext=(150000, 6),
                    arrowprops=dict(arrowstyle='->'),
                    fontsize=9, color='red')

# Límite → define hasta dónde llega el eje Y
axes[0,1].set_ylim(0, 220000)

# Generar una presentación con gráficos finales
plt.tight_layout()
plt.show()




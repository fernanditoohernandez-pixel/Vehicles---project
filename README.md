# Vehicles---project — Cuadro de Mandos de Anuncios de Vehículos

Aplicación web interactiva construida con **Streamlit** y **Plotly Express** para explorar anuncios de venta de vehículos en EE. UU. mediante filtros visuales, detección de valores atípicos y revisión del impacto de la limpieza de datos.

🔗 **Demo en vivo:** https://vehicles-project-djj3.onrender.com/ *(la primera carga puede tardar unos segundos si la instancia estaba inactiva)*

## Funcionalidades
- **Vista previa de datos:** inspección rápida del esquema y registros tras la limpieza.
- **Histograma interactivo (casilla):** distribución del kilometraje (odómetro) para detectar tendencias de uso y el efecto de imputar nulos con la mediana.
- **Gráfico de dispersión (casilla):** relación precio vs. kilometraje para observar depreciación y localizar valores atípicos de alto costo.

## Metodología y preparación de datos
- Limpieza de tipos, tratamiento de valores faltantes y revisión de rangos extremos en el conjunto de anuncios (`vehicles_us.csv`).
- Generación de gráficos interactivos desacoplados de la exploración estática para facilitar revisiones rápidas sin código.

## Capturas
- `assets/preview.png` — Vista general y controles.
- `assets/histogram.png` — Distribución de odómetro.
- `assets/scatter.png` — Precio frente a kilometraje.

## Stack
`Python` · `pandas` · `Streamlit` · `Plotly Express` · `Git` · `GitHub` · `Render`

## Instalación y ejecución local
```bash
git clone [https://github.com/fernanditoohernandez-pixel/Vehicles---project.git](https://github.com/fernanditoohernandez-pixel/Vehicles---project.git)
cd Vehicles---project
pip install -r requirements.txt
streamlit run app.py

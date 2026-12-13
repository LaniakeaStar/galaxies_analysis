# IPRE Verano 2027 — Perturbaciones de gas, estrellas y materia oscura en discos galácticos

Proyecto con el Prof. Nicolás Garavito (IA-UC) y Jason Hunt.
Análisis de una simulación hidrodinámica (ChaNGa) de una galaxia tipo Vía Láctea,
en el espíritu de Stelea, Hunt & Johnston (2024, arXiv:2407.12095).

## Estructura
- `src/`        funciones reutilizables (carga de snapshots, selección de componentes)
- `notebooks/`  exploración (se suben **sin outputs**, ver abajo)
- `scripts/`    scripts que generan figuras o resultados
- `figures/`    figuras generadas (ignorado por git)

## Dónde corre
Los datos viven en el Binder de Flatiron (`PMR6_Host/`). El código se clona en `home/`
del Binder y se ejecuta ahí. GitHub es la copia de respaldo y la sincronización
entre el Binder, el notebook y el escritorio.

## Antes de hacer commit de un notebook
    jupyter nbconvert --clear-output --inplace notebooks/*.ipynb

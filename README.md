📊 Credit Risk & Collections Analysis Project
📌 Descripción

Este proyecto simula un sistema real de análisis de riesgo crediticio y recupero de deuda, similar a los utilizados por bancos y fintech.

Se desarrolla un pipeline completo en Python que:

    Genera datos simulados de clientes con préstamos

    Analiza el estado de mora

    Calcula probabilidad de recupero

    Evalúa el nivel de riesgo de cada cliente

Este tipo de análisis es utilizado para optimizar estrategias de cobranza y reducir pérdidas financieras.

🎯 Objetivos

Simular un entorno real de análisis crediticio

Aplicar técnicas de análisis de datos sobre préstamos y mora

Calcular indicadores clave como:

    Nivel de mora

    Probabilidad de recupero

    Score de riesgo

Construir un pipeline estructurado como en entornos profesionales

⚙️ Tecnologías utilizadas

    Python 3

    pandas

    numpy

    faker

🧠 Conceptos aplicados

    Análisis de mora (Delinquency analysis)

    Credit scoring

    Probability of recovery

    Data generation

    Data preprocessing

    Pipeline ETL

    Análisis de riesgo financiero

📂 Estructura del proyecto

    credit_scoring_project/
    
    │
    ├── data/
    │   ├── raw/
    │   └── processed/
    │
    ├── src/
    │   ├── data_generation.py
    │   ├── preprocessing.py
    │   ├── scoring.py
    │
    ├── main.py
    ├── requirements.txt
    └── README.md

🔄 Flujo del proyecto

El pipeline ejecuta los siguientes pasos:

    Generación de datos simulados de préstamos

    Limpieza y preparación de datos
 
    Cálculo de métricas de riesgo

    Estimación de probabilidad de recupero

    Clasificación de clientes según nivel de riesgo

📊 Variables analizadas

Ejemplos:

    loan_amount → monto del préstamo

    outstanding_balance → deuda pendiente

    days_past_due → días de atraso

    aging_bucket → categoría de mora

    recovery_probability → probabilidad de recupero

    risk_score → score de riesgo

💼 Aplicación en el mundo real

Este tipo de análisis es utilizado por:

    Bancos
    
    Fintech
    
    Empresas de crédito
    
    Equipos de cobranzas
    
    Analistas de riesgo

Para:
    
    Reducir pérdidas
    
    Priorizar cobranzas
    
    Evaluar riesgo de clientes
    
    Mejorar decisiones crediticias

▶️ Cómo ejecutar el proyecto

Instalar dependencias:

pip install -r requirements.txt


Ejecutar el proyecto:

python main.py

📈 Ejemplo de uso profesional

Este proyecto simula el trabajo de un:

    Data Analyst
    
    Risk Analyst
    
    Credit Risk Analyst

Data Analyst en fintech o banco

👨‍💻 Autor

Bruno Argañaraz
Data Analyst Jr
Python | SQL | Power BI | ETL | Data Analysis

⭐ Valor profesional

Este proyecto demuestra habilidades en:

Python aplicado a análisis financiero

Análisis de mora y recupero

Estructuración de proyectos de datos

Simulación de escenarios reales de negocio

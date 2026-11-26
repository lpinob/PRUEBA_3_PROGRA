# Sistema de Gestión de Menús, Costos y Mermas

## Evaluación N.º 3 - Programación Avanzada

### Identificación

- Alumno: Lucas Pino Belloni
- Curso: I CRIM Sistemas de Armas
- Institución: Academia Politécnica Militar
- Profesor: Dr. Carlos Santibáñez Rodríguez
- Fecha: 26 de noviembre de 2026

## Descripción del proyecto

Aplicación desarrollada en Python para gestionar la
preparación de menús, calcular cantidades de ingredientes,
costos de adquisición, pérdidas por merma y precios de venta.

El sistema utiliza Streamlit como interfaz gráfica y
Supabase como base de datos.

## Objetivo del proyecto

Automatizar la planificación de servicios de alimentación,
controlar los costos de preparación y reducir las pérdidas
económicas mediante el análisis de las mermas.

## Base de datos

La base de datos se encuentra alojada en Supabase y
contiene las siguientes tablas:

- ingredientes
- recetas
- detalle_recetas
- usuarios
- ordenes
- detalle_resultados

El sistema dispone de 10 ingredientes y 10 recetas,
permitiendo registrar las órdenes de preparación y sus
resultados económicos.

## Perfil Cocina

- Autenticación de usuario.
- Selección de menús.
- Ingreso y validación de cantidad de comensales.
- Cálculo de ingredientes necesarios.
- Cálculo de productos indivisibles.
- Visualización de cantidades y unidades de compra.
- Registro automático de órdenes en Supabase.
- Acceso restringido a información financiera.

## Perfil Administrador

- Autenticación de usuario.
- Indicadores gerenciales.
- Historial de preparaciones.
- Filtros por menú.
- Análisis de costos y mermas.
- Visualización de mermas físicas y económicas.
- Cálculo de ventas proyectadas.
- Gráficos comparativos.
- Búsqueda y ordenamiento de órdenes.
- Identificación de órdenes prioritarias.

## Motor de cálculo

El sistema permite determinar:

- Cantidad de ingredientes requeridos.
- Cantidad de productos que deben adquirirse.
- Costo total de preparación.
- Cantidad de productos sobrantes.
- Pérdida económica por merma.
- Costo real por plato.
- Precio de venta con un 25% de ganancia sobre el costo.

Se utiliza math.ceil para redondear las cantidades
de compra hacia arriba, considerando que los productos
son indivisibles y no pueden almacenarse posteriormente.

## Programación orientada a objetos

Se utiliza la clase Ingrediente para representar los
productos y realizar los cálculos de compra, rendimiento,
costos y mermas.

También se utilizan clases para implementar las diferentes
estructuras de datos del sistema.

## Tipos de datos abstractos

### Lista

Permite almacenar y gestionar los registros de órdenes,
ingredientes y recetas.

### Pila

Permite consultar las órdenes desde la más reciente
hasta la más antigua, utilizando el principio LIFO.

### Cola

Permite consultar las órdenes desde la más antigua
hasta la más reciente, utilizando el principio FIFO.

### Cola con prioridad

Permite jerarquizar las órdenes según su pérdida
económica por merma.

Las órdenes con mayores pérdidas tienen mayor prioridad
para su revisión por parte del administrador.

### Árbol binario

Permite organizar y buscar recetas mediante su nombre,
utilizando una estructura de árbol binario de búsqueda.

### Grafo

Permite representar las relaciones existentes entre
los ingredientes y las recetas.

Facilita la identificación de los menús que utilizan
un determinado ingrediente.

## Algoritmos implementados

### Búsqueda secuencial

Permite encontrar una orden mediante su número
de identificación, recorriendo los registros.

### Ordenamiento interno por burbuja

Permite ordenar registros de menor a mayor mediante
la comparación e intercambio de elementos consecutivos.

### Ordenamiento interno por selección

Permite ordenar registros de mayor a menor,
seleccionando el elemento de mayor valor.

### Ordenamiento externo por mezcla

Permite dividir los registros en bloques, ordenarlos
y almacenarlos temporalmente en archivos.

Posteriormente, los archivos son mezclados para
obtener los registros ordenados.

Esta implementación tiene un propósito académico,
ya que los datos originales y el resultado final
se mantienen como listas en memoria.

## Tecnologías utilizadas

- Python
- Visual Studio Code
- Streamlit
- Supabase
- Git
- GitHub

## Librerías utilizadas

- streamlit: interfaz gráfica.
- supabase: conexión con la base de datos.
- pandas: procesamiento y visualización de datos.
- math: operaciones matemáticas y redondeo.
- collections: implementación de colas.
- json: almacenamiento temporal de registros.
- heapq: cola con prioridad y mezcla de registros.
- tempfile: creación de archivos temporales.
- os: administración de rutas de archivos.

## Estructura del proyecto

    PRUEBA_3_PROGRA/
    |
    |-- database/
    |   |-- conexion.py
    |   |-- consultas.py
    |
    |-- servicios/
    |   |-- autenticacion.py
    |   |-- calculos.py
    |   |-- ingrediente.py
    |   |-- estructuras.py
    |   |-- gestion_tda.py
    |   |-- algoritmos.py
    |   |-- cola_prioridad.py
    |   |-- gestion_prioridad.py
    |
    |-- usuarios/
    |   |-- cocina.py
    |   |-- administrador.py
    |
    |-- .gitignore
    |-- app.py
    |-- requirements.txt
    |-- README.md

## Instalación y ejecución

Instalar las dependencias del proyecto:

    pip install -r requirements.txt

Crear el archivo local:

    .streamlit/secrets.toml

Configurar las credenciales de conexión:

    [supabase]
    SUPABASE_URL = "URL_DEL_PROYECTO"
    SUPABASE_KEY = "CLAVE_DEL_PROYECTO"

Para ejecutar el sistema se requiere acceso a una base
de datos Supabase con las tablas y registros correspondientes.

Ejecutar la aplicación:

    streamlit run app.py

## Seguridad

Las credenciales de conexión a Supabase se administran
mediante st.secrets.

El archivo .gitignore evita incorporar las credenciales,
el entorno virtual y los archivos temporales al repositorio.

La autenticación implementada corresponde a un prototipo
académico y requiere mejoras para un entorno de producción.

## Conclusión

El sistema permite automatizar la planificación de menús,
controlar los costos de preparación y analizar las pérdidas
económicas por merma.

La implementación de programación orientada a objetos,
tipos de datos abstractos y algoritmos de búsqueda y
ordenamiento permite organizar la información y facilitar
la toma de decisiones del administrador.

El proyecto integra los contenidos de Programación
Avanzada mediante una aplicación práctica conectada
a una base de datos.
# Sistema de Gestión de Menús, Costos y Mermas

## Evaluación N.º 3 - Programación Avanzada

### Autor
Lucas Pino Belloni

### Fecha
26 de noviembre de 2026

## Descripción del proyecto

Aplicación desarrollada en Python para gestionar la
preparación de menús, calcular cantidades de ingredientes,
costos de adquisición, pérdidas por merma y precios de venta.

El sistema utiliza Streamlit como interfaz gráfica y
Supabase como base de datos.

## Perfil Cocina

- Selección de menús.
- Ingreso y validación de cantidad de comensales.
- Cálculo de ingredientes necesarios.
- Visualización de cantidades y unidades de compra.
- Registro automático de órdenes en Supabase.
- Acceso restringido a información financiera.

## Perfil Administrador

- Indicadores gerenciales.
- Historial de preparaciones.
- Filtros por menú.
- Análisis de costos y mermas.
- Cálculo de ventas proyectadas.
- Gráficos comparativos.
- Búsqueda y ordenamiento de órdenes.

## Programación orientada a objetos

Se utiliza la clase Ingrediente para representar los
productos y realizar los cálculos de compra, rendimiento,
costos y mermas.

## Tipos de datos abstractos

- Listas: almacenamiento de registros.
- Pilas: consulta de órdenes recientes.
- Colas: consulta de órdenes antiguas.
- Árboles: búsqueda y organización de recetas.
- Grafos: relación entre recetas e ingredientes.

## Algoritmos implementados

- Búsqueda secuencial.
- Ordenamiento interno por burbuja.
- Ordenamiento interno por selección.
- Ordenamiento externo por mezcla de archivos.

## Tecnologías y librerías

- Python
- Streamlit
- Supabase
- Pandas
- Math
- Collections
- Json
- Heapq
- Tempfile
- Os

## Instalación

Instalar las dependencias:

    pip install -r requirements.txt

Configurar las credenciales de Supabase en el archivo
.streamlit/secrets.toml.

Ejecutar la aplicación:

    streamlit run app.py

## Seguridad

Las credenciales de conexión se mantienen fuera del
repositorio mediante el archivo .gitignore.

La autenticación implementada corresponde a un prototipo
académico y requiere mejoras para un entorno de producción.

## Conclusión

El sistema permite automatizar la planificación de menús,
controlar los costos de preparación y analizar las pérdidas
económicas por merma, facilitando la toma de decisiones
mediante herramientas de programación avanzada.
## MyWind

MyWind es una versión en MySQL de la base de datos de ejemplo *Northwind* de Microsoft Access 2010.

La base de datos de ejemplo Northwind incluida en Microsoft Access es un excelente esquema de aprendizaje para que una pequeña empresa gestione clientes, pedidos, inventario, compras, proveedores, envíos y empleados mediante contabilidad de partida simple. Sin embargo, quería experimentar con el esquema de Northwind usando [MySQL](http://www.mysql.com).

## ADVERTENCIA

- `northwind-02` (`northwind-02.mwb` y `northwind-02-sales-orders-and-shipping.png`) está en progreso y presumiblemente se relaciona con la mejora del modelo ERD en lo que respecta a pedidos de venta y envíos, pero los detalles específicos se perdieron con el tiempo. Si alguien logra resolverlo, agradecería sinceramente un *pull request* (crear un *issue* sería igual de apreciado). Gracias.

## Archivos

- **Modelo:**
  - `northwind.mwb` (MySQL Workbench v6.2)
- **Diagrama EER:**
  - `northwind-erd.pdf`
  - `northwind-erd.png`
- **Estructura:**
  - `northwind.sql`
  - `northwind-default-current-timestamp.sql` (usa `DEFAULT CURRENT_TIMESTAMP`, requiere MySQL 5.6.5+)
- **Datos:**
  - `northwind-data.sql`

## Creación de MyWind

- Se creó `Northwind.accdb` usando MS Access 2010 (Archivo > Nuevo > Plantillas de ejemplo > Northwind > Guardar como).
- Se generó un equivalente SQL básico del esquema Northwind para MySQL utilizando BullZip ["Access to MySQL"](http://www.bullzip.com). [1]
- Se reemplazaron los nombres de identificadores en `CamelCase` por `minusculas_con_guion_bajo`.
- Se reemplazaron los caracteres de espacio (`" "`) y barra diagonal (`"/"`) en los identificadores por `_guiones_bajos_`.
- Se renombraron las claves primarias de las tablas a `id`.
- Se renombraron las claves foráneas de las tablas a `xxx_id` (por ejemplo, `inventory_id`).
- Se cambiaron las columnas de fecha de creación y modificación de registros al tipo `DATETIME` (para evitar la restricción de rango de fechas UTC de 1997 a 2038 de `TIMESTAMP`, así como otras limitaciones).
- Se añadieron las relaciones de claves foráneas y se creó el diagrama ERD usando MySQL Workbench.
- Se importó el SQL en MySQL Workbench:
  - Se añadieron visualmente las relaciones de claves foráneas.
  - Se exportaron los diagramas EER.

## Créditos

- Fuente original: [dalers en GitHub](https://github.com/dalers).

----
[1]: BullZip *Access to MySQL* versión 5.1.242. *Access to MySQL* "...may be used free of charge for non-commercial purposes." (puede usarse de forma gratuita para fines no comerciales), http://www.bullzip.com, consultado el 2014-01-08.

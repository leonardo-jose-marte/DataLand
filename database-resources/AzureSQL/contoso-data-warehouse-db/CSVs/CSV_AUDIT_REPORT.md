### Auditoría de estructura CSV

- **Estado:** Análisis completo.
- **Directorio:** `C:\GitHub-WorkSpace\DataLand\database-samples-resources\sql-server-db-samples\database\contoso-data-warehouse-db\CSVs`.
- **Archivos CSV encontrados/analizados:** 25/25; faltantes: 0; adicionales: 0.
- **Filas de datos:** 34,326,192; analizados secuencialmente por streaming.
- No se ejecutó SQL ni se crearon tablas o bases de datos.

### Inventario
| Archivo | Columnas | Filas | Tamaño | Delimitador | Encabezado | Codificación | Saltos |
|---|---:|---:|---:|---|---|---|---|
| `DimAccount.csv` | 6 | 24 | 1,561 B | coma (,) | sí | UTF-8 sin BOM (muestra) | CRLF |
| `DimChannel.csv` | 3 | 4 | 115 B | coma (,) | sí | UTF-8 sin BOM (muestra) | CRLF |
| `DimCurrency.csv` | 3 | 28 | 641 B | coma (,) | sí | UTF-8 sin BOM (muestra) | CRLF |
| `DimCustomer.csv` | 15 | 18,870 | 1,781,676 B | coma (,) | no/no confirmado | UTF-8 sin BOM (muestra) | CRLF |
| `DimDate.csv` | 20 | 2,556 | 371,923 B | coma (,) | sí | UTF-8 sin BOM (muestra) | CRLF |
| `DimEmployee.csv` | 21 | 293 | 55,347 B | coma (,) | sí | UTF-8 sin BOM (muestra) | CRLF |
| `DimEntity.csv` | 8 | 421 | 43,117 B | coma (,) | sí | UTF-8 sin BOM (muestra) | CRLF |
| `DimGeography.csv` | 6 | 674 | 35,098 B | coma (,) | sí | UTF-8 sin BOM (muestra) | CRLF |
| `DimMachine.csv` | 14 | 7,816 | 2,404,745 B | coma (,) | sí | UTF-8 sin BOM (muestra) | CRLF |
| `DimOutage.csv` | 5 | 303 | 16,258 B | coma (,) | sí | UTF-8 sin BOM (muestra) | CRLF |
| `DimProduct.csv` | 22 | 2,233 | 530,412 B | coma (,) | sí | UTF-8 sin BOM (muestra) | CRLF |
| `DimProductCategory.csv` | 2 | 8 | 192 B | coma (,) | sí | UTF-8 sin BOM (muestra) | CRLF |
| `DimProductSubcategory.csv` | 3 | 44 | 977 B | coma (,) | sí | UTF-8 sin BOM (muestra) | CRLF |
| `DimPromotion.csv` | 5 | 28 | 1,761 B | coma (,) | sí | UTF-8 sin BOM (muestra) | CRLF |
| `DimSalesTerritory.csv` | 10 | 265 | 18,577 B | coma (,) | sí | UTF-8 sin BOM (muestra) | CRLF |
| `DimScenario.csv` | 2 | 3 | 58 B | coma (,) | sí | UTF-8 sin BOM (muestra) | CRLF |
| `DimStore.csv` | 16 | 306 | 44,126 B | coma (,) | sí | UTF-8 sin BOM (muestra) | CRLF |
| `FactExchangeRate.csv` | 5 | 773 | 25,775 B | coma (,) | sí | UTF-8 sin BOM (muestra) | CRLF |
| `FactInventory.csv` | 13 | 8,013,099 | 437,221,081 B | coma (,) | sí | UTF-8 sin BOM (muestra) | CRLF |
| `FactITMachine.csv` | 5 | 23,283 | 1,250,222 B | coma (,) | sí | UTF-8 sin BOM (muestra) | CRLF |
| `FactITSLA.csv` | 8 | 4,925 | 355,274 B | coma (,) | sí | UTF-8 sin BOM (muestra) | CRLF |
| `FactOnlineSales.csv` | 18 | 12,627,608 | 1,238,785,148 B | coma (,) | sí | UTF-8 sin BOM (muestra) | CRLF |
| `FactSales.csv` | 16 | 3,406,089 | 262,590,881 B | coma (,) | sí | UTF-8 sin BOM (muestra) | CRLF |
| `FactSalesQuota.csv` | 10 | 7,465,911 | 421,175,210 B | coma (,) | sí | UTF-8 sin BOM (muestra) | CRLF |
| `FactStrategyPlan.csv` | 8 | 2,750,628 | 115,430,569 B | coma (,) | sí | UTF-8 sin BOM (muestra) | CRLF |


### Detalle por archivo

#### `DimAccount.csv`
- Ruta completa: `C:\GitHub-WorkSpace\DataLand\database-samples-resources\sql-server-db-samples\database\contoso-data-warehouse-db\CSVs\DimAccount.csv`; tamaño 1,561 bytes; extensión `.csv`.
- Delimitador: coma (,); encabezado: sí; parser de comillas: Parser CSV estricto terminó sin error.
- Codificación: UTF-8 sin BOM (muestra); saltos: CRLF; filas de datos: 24; vacías: 0; cantidad de columnas irregular: 0.
- **Columnas exactas en orden:** `AccountKey`, `ParentAccountKey`, `AccountName`, `AccountDescription`, `AccountType`, `ValueType`.

#### `DimChannel.csv`
- Ruta completa: `C:\GitHub-WorkSpace\DataLand\database-samples-resources\sql-server-db-samples\database\contoso-data-warehouse-db\CSVs\DimChannel.csv`; tamaño 115 bytes; extensión `.csv`.
- Delimitador: coma (,); encabezado: sí; parser de comillas: Parser CSV estricto terminó sin error.
- Codificación: UTF-8 sin BOM (muestra); saltos: CRLF; filas de datos: 4; vacías: 0; cantidad de columnas irregular: 0.
- **Columnas exactas en orden:** `ChannelKey`, `ChannelName`, `ChannelDescription`.

#### `DimCurrency.csv`
- Ruta completa: `C:\GitHub-WorkSpace\DataLand\database-samples-resources\sql-server-db-samples\database\contoso-data-warehouse-db\CSVs\DimCurrency.csv`; tamaño 641 bytes; extensión `.csv`.
- Delimitador: coma (,); encabezado: sí; parser de comillas: Parser CSV estricto terminó sin error.
- Codificación: UTF-8 sin BOM (muestra); saltos: CRLF; filas de datos: 28; vacías: 0; cantidad de columnas irregular: 0.
- **Columnas exactas en orden:** `CurrencyKey`, `CurrencyName`, `CurrencyDescription`.

#### `DimCustomer.csv`
- Ruta completa: `C:\GitHub-WorkSpace\DataLand\database-samples-resources\sql-server-db-samples\database\contoso-data-warehouse-db\CSVs\DimCustomer.csv`; tamaño 1,781,676 bytes; extensión `.csv`.
- Delimitador: coma (,); encabezado: no/no confirmado; parser de comillas: Parser CSV estricto terminó sin error.
- Codificación: UTF-8 sin BOM (muestra); saltos: CRLF; filas de datos: 18,870; vacías: 0; cantidad de columnas irregular: 0.
- **Columnas exactas en orden:** `campo_1`, `campo_2`, `campo_3`, `campo_4`, `campo_5`, `campo_6`, `campo_7`, `campo_8`, `campo_9`, `campo_10`, `campo_11`, `campo_12`, `campo_13`, `campo_14`, `campo_15`.

#### `DimDate.csv`
- Ruta completa: `C:\GitHub-WorkSpace\DataLand\database-samples-resources\sql-server-db-samples\database\contoso-data-warehouse-db\CSVs\DimDate.csv`; tamaño 371,923 bytes; extensión `.csv`.
- Delimitador: coma (,); encabezado: sí; parser de comillas: Parser CSV estricto terminó sin error.
- Codificación: UTF-8 sin BOM (muestra); saltos: CRLF; filas de datos: 2,556; vacías: 0; cantidad de columnas irregular: 0.
- **Columnas exactas en orden:** `DateKey`, `CalendarYear`, `CalendarYearLabel`, `CalendarHalfYearLabel`, `CalendarQuarterLabel`, `CalendarMonthLabel`, `CalendarWeekLabel`, `CalendarDayOfWeekLabel`, `FiscalYear`, `FiscalYearLabel`, `FiscalHalfYearLabel`, `FiscalQuarterLabel`, `FiscalMonthLabel`, `IsWorkDay`, `IsHoliday`, `EuropeSeason`, `NorthAmericaSeason`, `AsiaSeason`, `MonthNumber`, `CalendarDayOfWeekNumber`.

#### `DimEmployee.csv`
- Ruta completa: `C:\GitHub-WorkSpace\DataLand\database-samples-resources\sql-server-db-samples\database\contoso-data-warehouse-db\CSVs\DimEmployee.csv`; tamaño 55,347 bytes; extensión `.csv`.
- Delimitador: coma (,); encabezado: sí; parser de comillas: Parser CSV estricto terminó sin error.
- Codificación: UTF-8 sin BOM (muestra); saltos: CRLF; filas de datos: 293; vacías: 0; cantidad de columnas irregular: 0.
- **Columnas exactas en orden:** `EmployeeKey`, `ParentEmployeeKey`, `FirstName`, `LastName`, `Title`, `HireDate`, `BirthDate`, `EmailAddress`, `Phone`, `EmergencyContactName`, `EmergencyContactPhone`, `Gender`, `PayFrequency`, `BaseRate`, `VacationHours`, `DepartmentName`, `StartDate`, `Status`, `SalaryStatus`, `IsSalesPerson`, `IsMarried`.

#### `DimEntity.csv`
- Ruta completa: `C:\GitHub-WorkSpace\DataLand\database-samples-resources\sql-server-db-samples\database\contoso-data-warehouse-db\CSVs\DimEntity.csv`; tamaño 43,117 bytes; extensión `.csv`.
- Delimitador: coma (,); encabezado: sí; parser de comillas: Parser CSV estricto terminó sin error.
- Codificación: UTF-8 sin BOM (muestra); saltos: CRLF; filas de datos: 421; vacías: 0; cantidad de columnas irregular: 0.
- **Columnas exactas en orden:** `EntityKey`, `ParentEntityKey`, `ParentEntityLabel`, `EntityName`, `EntityDescription`, `EntityType`, `StartDate`, `Status`.

#### `DimGeography.csv`
- Ruta completa: `C:\GitHub-WorkSpace\DataLand\database-samples-resources\sql-server-db-samples\database\contoso-data-warehouse-db\CSVs\DimGeography.csv`; tamaño 35,098 bytes; extensión `.csv`.
- Delimitador: coma (,); encabezado: sí; parser de comillas: Parser CSV estricto terminó sin error.
- Codificación: UTF-8 sin BOM (muestra); saltos: CRLF; filas de datos: 674; vacías: 0; cantidad de columnas irregular: 0.
- **Columnas exactas en orden:** `GeographyKey`, `GeographyType`, `ContinentName`, `CityName`, `StateProvinceName`, `RegionCountryName`.

#### `DimMachine.csv`
- Ruta completa: `C:\GitHub-WorkSpace\DataLand\database-samples-resources\sql-server-db-samples\database\contoso-data-warehouse-db\CSVs\DimMachine.csv`; tamaño 2,404,745 bytes; extensión `.csv`.
- Delimitador: coma (,); encabezado: sí; parser de comillas: Parser CSV estricto terminó sin error.
- Codificación: UTF-8 sin BOM (muestra); saltos: CRLF; filas de datos: 7,816; vacías: 0; cantidad de columnas irregular: 0.
- **Columnas exactas en orden:** `MachineKey`, `StoreKey`, `MachineType`, `MachineName`, `MachineDescription`, `VendorName`, `MachineOS`, `MachineSource`, `MachineHardware`, `MachineSoftware`, `Status`, `ServiceStartDate`, `DecommissionDate`, `LastModifiedDate`.

#### `DimOutage.csv`
- Ruta completa: `C:\GitHub-WorkSpace\DataLand\database-samples-resources\sql-server-db-samples\database\contoso-data-warehouse-db\CSVs\DimOutage.csv`; tamaño 16,258 bytes; extensión `.csv`.
- Delimitador: coma (,); encabezado: sí; parser de comillas: Parser CSV estricto terminó sin error.
- Codificación: UTF-8 sin BOM (muestra); saltos: CRLF; filas de datos: 303; vacías: 0; cantidad de columnas irregular: 0.
- **Columnas exactas en orden:** `OutageKey`, `OutageName`, `OutageType`, `OutageTypeDescription`, `OutageSubType`.

#### `DimProduct.csv`
- Ruta completa: `C:\GitHub-WorkSpace\DataLand\database-samples-resources\sql-server-db-samples\database\contoso-data-warehouse-db\CSVs\DimProduct.csv`; tamaño 530,412 bytes; extensión `.csv`.
- Delimitador: coma (,); encabezado: sí; parser de comillas: Parser CSV estricto terminó sin error.
- Codificación: UTF-8 sin BOM (muestra); saltos: CRLF; filas de datos: 2,233; vacías: 0; cantidad de columnas irregular: 0.
- **Columnas exactas en orden:** `ProductKey`, `ProductName`, `ProductDescription`, `ProductSubcategoryKey`, `Manufacturer`, `BrandName`, `ClassID`, `ClassName`, `StyleID`, `StyleName`, `ColorID`, `ColorName`, `Weight`, `WeightUnitMeasureID`, `UnitOfMeasureID`, `UnitOfMeasureName`, `StockTypeID`, `StockTypeName`, `UnitCost`, `UnitPrice`, `AvailableForSaleDate`, `Status`.

#### `DimProductCategory.csv`
- Ruta completa: `C:\GitHub-WorkSpace\DataLand\database-samples-resources\sql-server-db-samples\database\contoso-data-warehouse-db\CSVs\DimProductCategory.csv`; tamaño 192 bytes; extensión `.csv`.
- Delimitador: coma (,); encabezado: sí; parser de comillas: Parser CSV estricto terminó sin error.
- Codificación: UTF-8 sin BOM (muestra); saltos: CRLF; filas de datos: 8; vacías: 0; cantidad de columnas irregular: 0.
- **Columnas exactas en orden:** `ProductCategoryKey`, `ProductCategoryName`.

#### `DimProductSubcategory.csv`
- Ruta completa: `C:\GitHub-WorkSpace\DataLand\database-samples-resources\sql-server-db-samples\database\contoso-data-warehouse-db\CSVs\DimProductSubcategory.csv`; tamaño 977 bytes; extensión `.csv`.
- Delimitador: coma (,); encabezado: sí; parser de comillas: Parser CSV estricto terminó sin error.
- Codificación: UTF-8 sin BOM (muestra); saltos: CRLF; filas de datos: 44; vacías: 0; cantidad de columnas irregular: 0.
- **Columnas exactas en orden:** `ProductSubcategoryKey`, `ProductSubcategoryName`, `ProductCategoryKey`.

#### `DimPromotion.csv`
- Ruta completa: `C:\GitHub-WorkSpace\DataLand\database-samples-resources\sql-server-db-samples\database\contoso-data-warehouse-db\CSVs\DimPromotion.csv`; tamaño 1,761 bytes; extensión `.csv`.
- Delimitador: coma (,); encabezado: sí; parser de comillas: Parser CSV estricto terminó sin error.
- Codificación: UTF-8 sin BOM (muestra); saltos: CRLF; filas de datos: 28; vacías: 0; cantidad de columnas irregular: 0.
- **Columnas exactas en orden:** `PromotionKey`, `PromotionName`, `DiscountPercent`, `PromotionType`, `PromotionCategory`.

#### `DimSalesTerritory.csv`
- Ruta completa: `C:\GitHub-WorkSpace\DataLand\database-samples-resources\sql-server-db-samples\database\contoso-data-warehouse-db\CSVs\DimSalesTerritory.csv`; tamaño 18,577 bytes; extensión `.csv`.
- Delimitador: coma (,); encabezado: sí; parser de comillas: Parser CSV estricto terminó sin error.
- Codificación: UTF-8 sin BOM (muestra); saltos: CRLF; filas de datos: 265; vacías: 0; cantidad de columnas irregular: 0.
- **Columnas exactas en orden:** `SalesTerritoryKey`, `GeographyKey`, `SalesTerritoryName`, `SalesTerritoryRegion`, `SalesTerritoryCountry`, `SalesTerritoryGroup`, `SalesTerritoryLevel`, `SalesTerritoryManager`, `Status`, `EmployeeKey`.

#### `DimScenario.csv`
- Ruta completa: `C:\GitHub-WorkSpace\DataLand\database-samples-resources\sql-server-db-samples\database\contoso-data-warehouse-db\CSVs\DimScenario.csv`; tamaño 58 bytes; extensión `.csv`.
- Delimitador: coma (,); encabezado: sí; parser de comillas: Parser CSV estricto terminó sin error.
- Codificación: UTF-8 sin BOM (muestra); saltos: CRLF; filas de datos: 3; vacías: 0; cantidad de columnas irregular: 0.
- **Columnas exactas en orden:** `ScenarioKey`, `ScenarioName`.

#### `DimStore.csv`
- Ruta completa: `C:\GitHub-WorkSpace\DataLand\database-samples-resources\sql-server-db-samples\database\contoso-data-warehouse-db\CSVs\DimStore.csv`; tamaño 44,126 bytes; extensión `.csv`.
- Delimitador: coma (,); encabezado: sí; parser de comillas: Parser CSV estricto terminó sin error.
- Codificación: UTF-8 sin BOM (muestra); saltos: CRLF; filas de datos: 306; vacías: 0; cantidad de columnas irregular: 0.
- **Columnas exactas en orden:** `StoreKey`, `GeographyKey`, `StoreManager`, `StoreType`, `StoreName`, `Status`, `OpenDate`, `CloseDate`, `EntityKey`, `StorePhone`, `StoreFax`, `CloseReason`, `EmployeeCount`, `SellingAreaSize`, `LastRemodelDate`, `EmployeeKey`.

#### `FactExchangeRate.csv`
- Ruta completa: `C:\GitHub-WorkSpace\DataLand\database-samples-resources\sql-server-db-samples\database\contoso-data-warehouse-db\CSVs\FactExchangeRate.csv`; tamaño 25,775 bytes; extensión `.csv`.
- Delimitador: coma (,); encabezado: sí; parser de comillas: Parser CSV estricto terminó sin error.
- Codificación: UTF-8 sin BOM (muestra); saltos: CRLF; filas de datos: 773; vacías: 0; cantidad de columnas irregular: 0.
- **Columnas exactas en orden:** `ExchangeRateKey`, `CurrencyKey`, `DateKey`, `AverageRate`, `EndOfDayRate`.

#### `FactInventory.csv`
- Ruta completa: `C:\GitHub-WorkSpace\DataLand\database-samples-resources\sql-server-db-samples\database\contoso-data-warehouse-db\CSVs\FactInventory.csv`; tamaño 437,221,081 bytes; extensión `.csv`.
- Delimitador: coma (,); encabezado: sí; parser de comillas: Parser CSV estricto terminó sin error.
- Codificación: UTF-8 sin BOM (muestra); saltos: CRLF; filas de datos: 8,013,099; vacías: 0; cantidad de columnas irregular: 0.
- **Columnas exactas en orden:** `InventoryKey`, `DateKey`, `StoreKey`, `ProductKey`, `CurrencyKey`, `OnHandQuantity`, `OnOrderQuantity`, `SafetyStockQuantity`, `UnitCost`, `DaysInStock`, `MinDayInStock`, `MaxDayInStock`, `Aging`.

#### `FactITMachine.csv`
- Ruta completa: `C:\GitHub-WorkSpace\DataLand\database-samples-resources\sql-server-db-samples\database\contoso-data-warehouse-db\CSVs\FactITMachine.csv`; tamaño 1,250,222 bytes; extensión `.csv`.
- Delimitador: coma (,); encabezado: sí; parser de comillas: Parser CSV estricto terminó sin error.
- Codificación: UTF-8 sin BOM (muestra); saltos: CRLF; filas de datos: 23,283; vacías: 0; cantidad de columnas irregular: 0.
- **Columnas exactas en orden:** `ITMachinekey`, `MachineKey`, `DateKey`, `CostAmount`, `CostType`.

#### `FactITSLA.csv`
- Ruta completa: `C:\GitHub-WorkSpace\DataLand\database-samples-resources\sql-server-db-samples\database\contoso-data-warehouse-db\CSVs\FactITSLA.csv`; tamaño 355,274 bytes; extensión `.csv`.
- Delimitador: coma (,); encabezado: sí; parser de comillas: Parser CSV estricto terminó sin error.
- Codificación: UTF-8 sin BOM (muestra); saltos: CRLF; filas de datos: 4,925; vacías: 0; cantidad de columnas irregular: 0.
- **Columnas exactas en orden:** `ITSLAkey`, `DateKey`, `StoreKey`, `MachineKey`, `OutageKey`, `OutageStartTime`, `OutageEndTime`, `DownTime`.

#### `FactOnlineSales.csv`
- Ruta completa: `C:\GitHub-WorkSpace\DataLand\database-samples-resources\sql-server-db-samples\database\contoso-data-warehouse-db\CSVs\FactOnlineSales.csv`; tamaño 1,238,785,148 bytes; extensión `.csv`.
- Delimitador: coma (,); encabezado: sí; parser de comillas: Parser CSV estricto terminó sin error.
- Codificación: UTF-8 sin BOM (muestra); saltos: CRLF; filas de datos: 12,627,608; vacías: 0; cantidad de columnas irregular: 0.
- **Columnas exactas en orden:** `OnlineSalesKey`, `DateKey`, `StoreKey`, `ProductKey`, `PromotionKey`, `CurrencyKey`, `CustomerKey`, `SalesOrderNumber`, `SalesOrderLineNumber`, `SalesQuantity`, `SalesAmount`, `ReturnQuantity`, `ReturnAmount`, `DiscountQuantity`, `DiscountAmount`, `TotalCost`, `UnitCost`, `UnitPrice`.

#### `FactSales.csv`
- Ruta completa: `C:\GitHub-WorkSpace\DataLand\database-samples-resources\sql-server-db-samples\database\contoso-data-warehouse-db\CSVs\FactSales.csv`; tamaño 262,590,881 bytes; extensión `.csv`.
- Delimitador: coma (,); encabezado: sí; parser de comillas: Parser CSV estricto terminó sin error.
- Codificación: UTF-8 sin BOM (muestra); saltos: CRLF; filas de datos: 3,406,089; vacías: 0; cantidad de columnas irregular: 0.
- **Columnas exactas en orden:** `SalesKey`, `DateKey`, `channelKey`, `StoreKey`, `ProductKey`, `PromotionKey`, `CurrencyKey`, `UnitCost`, `UnitPrice`, `SalesQuantity`, `ReturnQuantity`, `ReturnAmount`, `DiscountQuantity`, `DiscountAmount`, `TotalCost`, `SalesAmount`.

#### `FactSalesQuota.csv`
- Ruta completa: `C:\GitHub-WorkSpace\DataLand\database-samples-resources\sql-server-db-samples\database\contoso-data-warehouse-db\CSVs\FactSalesQuota.csv`; tamaño 421,175,210 bytes; extensión `.csv`.
- Delimitador: coma (,); encabezado: sí; parser de comillas: Parser CSV estricto terminó sin error.
- Codificación: UTF-8 sin BOM (muestra); saltos: CRLF; filas de datos: 7,465,911; vacías: 0; cantidad de columnas irregular: 0.
- **Columnas exactas en orden:** `SalesQuotaKey`, `ChannelKey`, `StoreKey`, `ProductKey`, `DateKey`, `CurrencyKey`, `ScenarioKey`, `SalesQuantityQuota`, `SalesAmountQuota`, `GrossMarginQuota`.

#### `FactStrategyPlan.csv`
- Ruta completa: `C:\GitHub-WorkSpace\DataLand\database-samples-resources\sql-server-db-samples\database\contoso-data-warehouse-db\CSVs\FactStrategyPlan.csv`; tamaño 115,430,569 bytes; extensión `.csv`.
- Delimitador: coma (,); encabezado: sí; parser de comillas: Parser CSV estricto terminó sin error.
- Codificación: UTF-8 sin BOM (muestra); saltos: CRLF; filas de datos: 2,750,628; vacías: 0; cantidad de columnas irregular: 0.
- **Columnas exactas en orden:** `StrategyPlanKey`, `DateKey`, `EntityKey`, `ScenarioKey`, `AccountKey`, `CurrencyKey`, `ProductCategoryKey`, `Amount`.

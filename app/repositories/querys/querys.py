

## Query para informe general
## parametros opcionales para filtrar, ordenar y limitar resultados
# w = where
# l = limit
# o = order by

general_grid = """SELECT 
  id radicado, 
  summary asunto, 
  description descripcion, 
  created_at creado, 
  updated_at actualizado, 
  due_date expira, 
  (cast(created_at as date) - cast(current_date('UTC') as date)) dias_transcurridos, 
  reporter_name reportador, 
  reporter_email email_reportador, 
  handler_name responsable, 
  handler_email email_responsable,
  status_name estado, 
  priority_name prioridad, 
  severity_name severidad
FROM `capable-arbor-209819.mantis_reporte.mantis_reporte_general`
{w}
{l}
{o}
;"""

## Query para informe con columnas personalizadas
#  columnas fijas
#  id radicado, summary asunto, description descripcion, status_name estado,  priority_name prioridad,  severity_name severidad

## parametros opcionales para filtrar, ordenar y limitar resultados
#  c = columnas
#  w = where
#  l = limit
#  o = order by

general_grid = """SELECT 
  id radicado, 
  summary asunto, 
  description descripcion, 
  {c}
  status_name estado, 
  priority_name prioridad, 
  severity_name severidad
FROM `capable-arbor-209819.mantis_reporte.mantis_reporte_general`
{w}
{l}
{o}
;"""

## Query para captar usuarios y crear barra desplegable
deplegable_usuarios ="""SELECT 
  distinct id_usuario, 
  case 
    when usuario is null 
    then 'no identificado' 
    else usuario 
  end usuario 
from (
  SELECT
    distinct handler_id id_usuario,
    handler_name usuario, 
  FROM `capable-arbor-209819.mantis_reporte.mantis_reporte_general`
    union all
  SELECT
    distinct reporter_id id_usuario,
    reporter_name usuario, 
  FROM `capable-arbor-209819.mantis_reporte.mantis_reporte_general`
    union all
  SELECT
    distinct resolution_id id_usuario,
    resolution_name usuario, 
  FROM `capable-arbor-209819.mantis_reporte.mantis_reporte_general`
) order by usuario;"""


## Query para captar los estados y generar barra desplegable
deplegable_estados = """SELECT
  distinct status_name estado,
FROM `capable-arbor-209819.mantis_reporte.mantis_reporte_general`;
"""

## Query para captar prioridades
deplegable_prioridades = """SELECT
  distinct priority_name prioridad,
FROM `capable-arbor-209819.mantis_reporte.mantis_reporte_general`;"""


## Query para captar severidad
deplegable_severidad = """SELECT
  distinct severity_name severidad
FROM `capable-arbor-209819.mantis_reporte.mantis_reporte_general`;"""


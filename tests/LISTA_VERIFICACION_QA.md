# Lista de verificación de calidad - ITLA TaskFlow

## 1. Autenticación
- [x] El usuario puede registrarse.
- [x] El usuario puede iniciar sesión.
- [x] El usuario puede cerrar sesión.
- [x] Las páginas privadas requieren autenticación.

## 2. Gestión de tareas
- [x] Se pueden crear tareas.
- [x] Se pueden consultar las tareas.
- [x] Se pueden actualizar las tareas.
- [x] Se pueden eliminar las tareas.
- [x] Se validan los campos obligatorios del formulario de registro.

## 3. Búsqueda y filtros
- [x] La búsqueda permite localizar tareas.
- [x] El filtro por estado funciona.
- [x] El filtro por prioridad funciona.
- [x] Se puede limpiar la búsqueda y los filtros.

## 4. Base de datos
- [x] La conexión con MySQL funciona.
- [x] Los registros se almacenan y pueden consultarse.
- [ ] Las migraciones se pueden aplicar.

## 5. Interfaz
- [x] Las páginas utilizadas en las pruebas cargan correctamente.
- [ ] Los formularios muestran mensajes de validación.
- [ ] Los mensajes de confirmación y error son visibles en todos los casos.

## Resultado de la revisión

Estado: 15 pruebas automatizadas aprobadas de 15 ejecutadas.

Resultado: 100 % de pruebas aprobadas.

Observaciones:
- Se ejecutaron 15 pruebas automatizadas utilizando Selenium y pytest.
- Todas las pruebas finalizaron correctamente.
- Se verificaron el registro, inicio de sesión, cierre de sesión,
  autenticación, contraseñas incorrectas y campos obligatorios.
- Se verificaron las operaciones CRUD de tareas.
- Se verificaron la búsqueda, los filtros por estado y prioridad,
  y la limpieza de los filtros.
- Se generaron capturas de pantalla como evidencia.
- Se verificó la conexión con MySQL y la consulta de registros.
- La migración actual coincide con la última migración disponible.
- Se generó el reporte HTML actualizado con los resultados de las 15 pruebas.
- El reporte se encuentra en: evidencias/reportes/reporte_qa.html

Responsable de revisión: __________________

Fecha: 02/12/2026

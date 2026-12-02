# Lista de verificación de calidad - ITLA TaskFlow

## 1. Autenticación
- [x] El usuario puede registrarse.
- [x] El usuario puede iniciar sesión.
- [ ] El usuario puede cerrar sesión.
- [x] Las páginas privadas requieren autenticación.

## 2. Gestión de tareas
- [x] Se pueden crear tareas.
- [x] Se pueden consultar las tareas.
- [x] Se pueden actualizar las tareas.
- [x] Se pueden eliminar las tareas.
- [ ] Se validan los campos obligatorios.

## 3. Búsqueda y filtros
- [x] La búsqueda permite localizar tareas.
- [x] El filtro por estado funciona.
- [ ] El filtro por prioridad funciona.
- [ ] Se puede limpiar la búsqueda y los filtros.

## 4. Base de datos
- [ ] La conexión con MySQL funciona.
- [ ] Los registros se almacenan correctamente.
- [ ] Las migraciones se pueden aplicar.

## 5. Interfaz
- [ ] Las páginas cargan correctamente.
- [ ] Los formularios muestran mensajes de validación.
- [ ] Los mensajes de confirmación y error son visibles.

## Resultado de la revisión

Estado: 11 pruebas automatizadas aprobadas de 11 ejecutadas.

Observaciones:
- Se ejecutaron pruebas automatizadas con Selenium y pytest.
- Todas las pruebas ejecutadas finalizaron correctamente.
- Se verificaron registro, inicio de sesión, contraseña incorrecta,
  validación de contraseñas diferentes, CRUD de tareas,
  búsqueda, filtro por estado y protección de rutas.
- Se generaron capturas de pantalla como evidencia.
- Se generó el reporte HTML en:
  evidencias/reportes/reporte_qa.html
- Los puntos sin marcar están pendientes de verificación.

Responsable de revisión: __________________

Fecha: 02/12/2026

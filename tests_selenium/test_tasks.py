
import uuid
from pathlib import Path

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# ============================================================
# CONFIGURACIÓN
# ============================================================

CARPETA_CAPTURAS = Path("evidencias/capturas")
CARPETA_CAPTURAS.mkdir(parents=True, exist_ok=True)

PASSWORD = "Prueba12345"
TIEMPO_ESPERA = 15


# ============================================================
# FUNCIONES AUXILIARES
# ============================================================

def guardar_captura(driver, nombre):
    """Guarda una captura de pantalla de la prueba."""
    ruta = CARPETA_CAPTURAS / f"{nombre}.png"
    driver.save_screenshot(str(ruta))
    print(f"\nCaptura guardada: {ruta}")


def esperar_elemento(driver, localizador, tiempo=TIEMPO_ESPERA):
    """Espera hasta que un elemento esté presente."""
    return WebDriverWait(driver, tiempo).until(
        EC.presence_of_element_located(localizador)
    )


def hacer_clic_seguro(driver, elemento):
    """
    Desplaza el elemento al centro de la pantalla,
    espera que esté disponible y realiza el clic.
    """
    driver.execute_script(
        "arguments[0].scrollIntoView({block: 'center', inline: 'nearest'});",
        elemento
    )

    WebDriverWait(driver, TIEMPO_ESPERA).until(
        lambda d: elemento.is_displayed() and elemento.is_enabled()
    )

    WebDriverWait(driver, TIEMPO_ESPERA).until(
        lambda d: d.execute_script(
            """
            const rect = arguments[0].getBoundingClientRect();
            const x = rect.left + rect.width / 2;
            const y = rect.top + rect.height / 2;
            const elemento = document.elementFromPoint(x, y);
            return elemento === arguments[0] || arguments[0].contains(elemento);
            """,
            elemento
        )
    )

    elemento.click()


def obtener_fila_tarea(driver, titulo):
    """
    Obtiene la fila de una tarea específica.

    Utiliza una espera explícita que vuelve a localizar
    el elemento hasta que esté visible, evitando trabajar
    con referencias obsoletas.
    """
    xpath = (
        f"//tr[.//td[normalize-space()='{titulo}']]"
    )

    return WebDriverWait(driver, TIEMPO_ESPERA).until(
        EC.visibility_of_element_located((By.XPATH, xpath))
    )


def registrar_e_iniciar_sesion(driver, base_url):
    """Registra un usuario nuevo e inicia sesión."""

    identificador = uuid.uuid4().hex[:8]

    usuario = f"selenium_{identificador}"
    email = f"selenium_{identificador}@test.com"

    # --------------------------------------------------------
    # Registro
    # --------------------------------------------------------

    driver.get(f"{base_url}/register")

    esperar_elemento(driver, (By.ID, "username")).send_keys(usuario)
    driver.find_element(By.ID, "email").send_keys(email)
    driver.find_element(By.ID, "password").send_keys(PASSWORD)
    driver.find_element(By.ID, "confirm_password").send_keys(PASSWORD)

    boton_registro = driver.find_element(
        By.CSS_SELECTOR, "button[type='submit']"
    )

    hacer_clic_seguro(driver, boton_registro)

    # --------------------------------------------------------
    # Comprobar si el registro inició sesión automáticamente
    # --------------------------------------------------------

    driver.get(f"{base_url}/tasks/create")

    if "/login" in driver.current_url:
        esperar_elemento(driver, (By.ID, "email")).send_keys(email)
        driver.find_element(By.ID, "password").send_keys(PASSWORD)

        boton_login = driver.find_element(
            By.CSS_SELECTOR, "button[type='submit']"
        )

        hacer_clic_seguro(driver, boton_login)

        WebDriverWait(driver, TIEMPO_ESPERA).until(
            lambda d: "/login" not in d.current_url
        )

    # --------------------------------------------------------
    # Acceder al formulario de tareas
    # --------------------------------------------------------

    driver.get(f"{base_url}/tasks/create")

    esperar_elemento(driver, (By.ID, "title"))

    print(f"\nSesión iniciada correctamente: {usuario}")


def crear_tarea(
    driver,
    base_url,
    titulo,
    estado="pending",
    prioridad="medium"
):
    """Crea una tarea y comprueba que aparece en el listado."""

    driver.get(f"{base_url}/tasks/create")

    esperar_elemento(driver, (By.ID, "title")).send_keys(titulo)

    driver.find_element(By.ID, "description").send_keys(
        "Tarea creada mediante pruebas automatizadas con Selenium."
    )

    Select(
        driver.find_element(By.ID, "status")
    ).select_by_value(estado)

    Select(
        driver.find_element(By.ID, "priority")
    ).select_by_value(prioridad)

    boton_guardar = driver.find_element(
        By.CSS_SELECTOR, "button[type='submit']"
    )

    hacer_clic_seguro(driver, boton_guardar)

    # Comprobar que la tarea aparece después de guardarla.
    obtener_fila_tarea(driver, titulo)

    print(f"\nTarea creada correctamente: {titulo}")


# ============================================================
# QA-03: CREAR TAREA
# ============================================================

def test_crear_tarea(driver, base_url):

    registrar_e_iniciar_sesion(driver, base_url)

    titulo = f"QA03_Crear_{uuid.uuid4().hex[:6]}"

    crear_tarea(driver, base_url, titulo)

    fila = obtener_fila_tarea(driver, titulo)

    assert titulo in fila.text

    guardar_captura(driver, "QA03_crear_tarea")


# ============================================================
# QA-04: VISUALIZAR TAREAS
# ============================================================

def test_ver_tareas(driver, base_url):

    registrar_e_iniciar_sesion(driver, base_url)

    titulo = f"QA04_Ver_{uuid.uuid4().hex[:6]}"

    crear_tarea(driver, base_url, titulo)

    driver.get(f"{base_url}/tasks/")

    fila = obtener_fila_tarea(driver, titulo)

    assert titulo in fila.text

    guardar_captura(driver, "QA04_listar_tareas")


# ============================================================
# QA-05: EDITAR TAREA
# ============================================================

def test_editar_tarea(driver, base_url):

    registrar_e_iniciar_sesion(driver, base_url)

    titulo_original = f"QA05_Original_{uuid.uuid4().hex[:6]}"
    titulo_nuevo = f"QA05_Editada_{uuid.uuid4().hex[:6]}"

    crear_tarea(driver, base_url, titulo_original)

    fila = obtener_fila_tarea(driver, titulo_original)

    boton_editar = fila.find_element(
        By.XPATH, ".//a[normalize-space()='Editar']"
    )

    hacer_clic_seguro(driver, boton_editar)

    campo_titulo = esperar_elemento(
        driver, (By.ID, "title")
    )

    campo_titulo.clear()
    campo_titulo.send_keys(titulo_nuevo)

    Select(
        driver.find_element(By.ID, "status")
    ).select_by_value("in_progress")

    boton_guardar = driver.find_element(
        By.CSS_SELECTOR, "button[type='submit']"
    )

    hacer_clic_seguro(driver, boton_guardar)

    # Comprobar el nuevo título.
    fila_actualizada = obtener_fila_tarea(driver, titulo_nuevo)

    assert titulo_nuevo in fila_actualizada.text
    assert titulo_original not in driver.page_source

    guardar_captura(driver, "QA05_editar_tarea")


# ============================================================
# QA-06: ELIMINAR TAREA
# ============================================================

def test_eliminar_tarea(driver, base_url):

    registrar_e_iniciar_sesion(driver, base_url)

    titulo = f"QA06_Eliminar_{uuid.uuid4().hex[:6]}"

    crear_tarea(driver, base_url, titulo)

    fila = obtener_fila_tarea(driver, titulo)

    boton_eliminar = fila.find_element(
        By.XPATH, ".//button[normalize-space()='Eliminar']"
    )

    hacer_clic_seguro(driver, boton_eliminar)

    # Aceptar la confirmación de JavaScript.
    WebDriverWait(driver, TIEMPO_ESPERA).until(
        EC.alert_is_present()
    )

    driver.switch_to.alert.accept()

    # Esperar hasta que la tarea desaparezca.
    WebDriverWait(driver, TIEMPO_ESPERA).until(
        EC.invisibility_of_element_located(
            (By.XPATH, f"//td[normalize-space()='{titulo}']")
        )
    )

    assert titulo not in driver.page_source

    guardar_captura(driver, "QA06_eliminar_tarea")


# ============================================================
# QA-07: BUSCAR TAREA
# ============================================================

def test_buscar_tarea(driver, base_url):

    registrar_e_iniciar_sesion(driver, base_url)

    titulo = f"QA07_Buscar_{uuid.uuid4().hex[:6]}"

    crear_tarea(driver, base_url, titulo)

    driver.get(f"{base_url}/tasks/")

    campo_busqueda = esperar_elemento(
        driver, (By.ID, "q")
    )

    campo_busqueda.send_keys(titulo)

    formulario = campo_busqueda.find_element(
        By.XPATH, "./ancestor::form"
    )

    boton_buscar = formulario.find_element(
        By.CSS_SELECTOR, "button[type='submit']"
    )

    hacer_clic_seguro(driver, boton_buscar)

    fila = obtener_fila_tarea(driver, titulo)

    assert titulo in fila.text

    guardar_captura(driver, "QA07_buscar_tarea")


# ============================================================
# QA-08: FILTRAR TAREA POR ESTADO
# ============================================================

def test_filtrar_tarea_por_estado(driver, base_url):

    registrar_e_iniciar_sesion(driver, base_url)

    titulo = f"QA08_Filtro_{uuid.uuid4().hex[:6]}"

    crear_tarea(
        driver,
        base_url,
        titulo,
        estado="in_progress"
    )

    driver.get(f"{base_url}/tasks/")

    Select(
        esperar_elemento(driver, (By.ID, "status"))
    ).select_by_value("in_progress")

    formulario = driver.find_element(
        By.ID, "status"
    ).find_element(
        By.XPATH, "./ancestor::form"
    )

    boton_buscar = formulario.find_element(
        By.CSS_SELECTOR, "button[type='submit']"
    )

    hacer_clic_seguro(driver, boton_buscar)

    # Esperar a que la URL refleje el filtro seleccionado.
    WebDriverWait(driver, TIEMPO_ESPERA).until(
        EC.url_contains("status=in_progress")
    )

    # Volver a localizar la fila y esperar su contenido.
    xpath_fila = (
        f"//tr[.//td[normalize-space()='{titulo}']]"
    )

    WebDriverWait(driver, TIEMPO_ESPERA).until(
        EC.text_to_be_present_in_element(
            (By.XPATH, xpath_fila),
            titulo
        )
    )

    fila = obtener_fila_tarea(driver, titulo)

    assert titulo in fila.text

    guardar_captura(driver, "QA08_filtrar_estado")


# ============================================================
# QA-13: FILTRAR TAREAS POR PRIORIDAD
# ============================================================

def test_filtrar_tarea_por_prioridad(driver, base_url):

    registrar_e_iniciar_sesion(driver, base_url)

    identificador = uuid.uuid4().hex[:6]

    tarea_alta = f"QA13_Alta_{identificador}"
    tarea_media = f"QA13_Media_{identificador}"
    tarea_baja = f"QA13_Baja_{identificador}"

    # Crear tres tareas con prioridades diferentes
    crear_tarea(
        driver, base_url, tarea_alta,
        prioridad="high"
    )

    crear_tarea(
        driver, base_url, tarea_media,
        prioridad="medium"
    )

    crear_tarea(
        driver, base_url, tarea_baja,
        prioridad="low"
    )

    # Acceder al listado
    driver.get(f"{base_url}/tasks/")

    # Seleccionar prioridad alta
    Select(
        esperar_elemento(driver, (By.ID, "priority"))
    ).select_by_value("high")

    formulario = driver.find_element(
        By.ID, "priority"
    ).find_element(
        By.XPATH, "./ancestor::form"
    )

    boton_buscar = formulario.find_element(
        By.CSS_SELECTOR, "button[type='submit']"
    )

    hacer_clic_seguro(driver, boton_buscar)

    # Comprobar que aparece la tarea de prioridad alta
    fila_alta = obtener_fila_tarea(driver, tarea_alta)

    assert tarea_alta in fila_alta.text
    assert "Alta" in fila_alta.text

    # Comprobar que las demás tareas no aparecen
    assert tarea_media not in driver.page_source
    assert tarea_baja not in driver.page_source

    # Comprobar que el filtro permanece seleccionado
    prioridad_seleccionada = Select(
        driver.find_element(By.ID, "priority")
    ).first_selected_option

    assert prioridad_seleccionada.get_attribute("value") == "high"

    guardar_captura(driver, "QA13_filtrar_prioridad")


# ============================================================
# QA-14: LIMPIAR BÚSQUEDA Y FILTROS
# ============================================================

def test_limpiar_busqueda_y_filtros(driver, base_url):

    registrar_e_iniciar_sesion(driver, base_url)

    identificador = uuid.uuid4().hex[:6]

    tarea_alta = f"QA14_Alta_{identificador}"
    tarea_baja = f"QA14_Baja_{identificador}"

    # Crear dos tareas con prioridades diferentes
    crear_tarea(
        driver, base_url, tarea_alta,
        estado="pending",
        prioridad="high"
    )

    crear_tarea(
        driver, base_url, tarea_baja,
        estado="completed",
        prioridad="low"
    )

    # Abrir el listado
    driver.get(f"{base_url}/tasks/")

    # Aplicar búsqueda
    campo_busqueda = esperar_elemento(
        driver, (By.ID, "q")
    )
    campo_busqueda.send_keys(tarea_alta)

    # Aplicar filtros
    Select(
        driver.find_element(By.ID, "status")
    ).select_by_value("pending")

    Select(
        driver.find_element(By.ID, "priority")
    ).select_by_value("high")

    formulario = campo_busqueda.find_element(
        By.XPATH, "./ancestor::form"
    )

    boton_buscar = formulario.find_element(
        By.CSS_SELECTOR, "button[type='submit']"
    )

    hacer_clic_seguro(driver, boton_buscar)

    # Comprobar que los filtros están aplicados
    WebDriverWait(driver, TIEMPO_ESPERA).until(
        EC.url_contains("priority=high")
    )

    assert tarea_alta in driver.page_source
    assert tarea_baja not in driver.page_source

    # Pulsar Limpiar
    boton_limpiar = driver.find_element(
        By.XPATH, "//a[normalize-space()='Limpiar']"
    )

    hacer_clic_seguro(driver, boton_limpiar)

    # Esperar a que desaparezcan los parámetros GET
    WebDriverWait(driver, TIEMPO_ESPERA).until(
        lambda d: d.current_url == f"{base_url}/tasks/"
    )

    # Comprobar que los filtros están vacíos
    assert driver.find_element(By.ID, "q").get_attribute("value") == ""

    assert Select(
        driver.find_element(By.ID, "status")
    ).first_selected_option.get_attribute("value") == ""

    assert Select(
        driver.find_element(By.ID, "priority")
    ).first_selected_option.get_attribute("value") == ""

    # Comprobar que vuelven a aparecer ambas tareas
    assert tarea_alta in driver.page_source
    assert tarea_baja in driver.page_source

    guardar_captura(driver, "QA14_limpiar_filtros")

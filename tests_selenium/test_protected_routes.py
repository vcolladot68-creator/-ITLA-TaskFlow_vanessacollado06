
from selenium.webdriver.support.ui import WebDriverWait


def test_rutas_protegidas_sin_autenticacion(driver, base_url):
    """
    QA-10:
    Verifica que un usuario sin iniciar sesión
    no pueda acceder a las rutas privadas.
    """

    rutas_protegidas = [
        "/",
        "/tasks/",
        "/tasks/create"
    ]

    for ruta in rutas_protegidas:
        driver.get(base_url + ruta)

        # Esperar a que Flask complete la redirección.
        WebDriverWait(driver, 10).until(
            lambda navegador: "/login" in navegador.current_url
        )

        assert "/login" in driver.current_url, (
            f"La ruta {ruta} permitió el acceso sin autenticación."
        )

        print(
            f"Acceso protegido correctamente: {ruta} "
            f"-> {driver.current_url}"
        )

    # Evidencia de la última redirección.
    driver.save_screenshot(
        "evidencias/capturas/QA10_rutas_protegidas.png"
    )

    print(
        "Captura guardada: "
        "evidencias/capturas/QA10_rutas_protegidas.png"
    )

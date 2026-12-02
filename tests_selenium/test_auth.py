
import os
import uuid
import pytest

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


CARPETA_CAPTURAS = os.path.join(
    "evidencias", "capturas"
)


def guardar_captura(driver, nombre):
    os.makedirs(CARPETA_CAPTURAS, exist_ok=True)

    ruta = os.path.join(
        CARPETA_CAPTURAS,
        f"{nombre}.png"
    )

    driver.save_screenshot(ruta)
    print(f"Captura guardada: {ruta}")


def registrar_usuario(driver, base_url):
    identificador = uuid.uuid4().hex[:8]

    usuario = f"selenium_{identificador}"
    correo = f"{usuario}@test.com"
    password = "Prueba12345"

    driver.get(f"{base_url}/register")

    driver.find_element(By.ID, "username").send_keys(usuario)
    driver.find_element(By.ID, "email").send_keys(correo)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "confirm_password").send_keys(password)

    driver.find_element(
        By.CSS_SELECTOR, "button[type='submit']"
    ).click()

    return usuario, correo, password


def test_registro_exitoso(driver, base_url):
    usuario, correo, password = registrar_usuario(
        driver, base_url
    )

    WebDriverWait(driver, 10).until(
        EC.url_contains("/login")
    )

    assert "/login" in driver.current_url

    assert "correctamente" in driver.page_source

    guardar_captura(driver, "QA01_registro_exitoso")


def test_login_exitoso(driver, base_url):
    usuario, correo, password = registrar_usuario(
        driver, base_url
    )

    WebDriverWait(driver, 10).until(
        EC.url_contains("/login")
    )

    driver.find_element(By.ID, "email").send_keys(correo)
    driver.find_element(By.ID, "password").send_keys(password)

    driver.find_element(
        By.CSS_SELECTOR, "button[type='submit']"
    ).click()

    WebDriverWait(driver, 10).until(
        EC.url_to_be(f"{base_url}/")
    )

    assert driver.current_url == f"{base_url}/"

    guardar_captura(driver, "QA02_login_exitoso")


def test_login_password_incorrecta(driver, base_url):
    driver.get(f"{base_url}/login")

    driver.find_element(
        By.ID, "email"
    ).send_keys("usuario_inexistente@test.com")

    driver.find_element(
        By.ID, "password"
    ).send_keys("PasswordIncorrecta123")

    driver.find_element(
        By.CSS_SELECTOR, "button[type='submit']"
    ).click()

    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located(
            (By.CLASS_NAME, "alert")
        )
    )

    assert "incorrectos" in driver.page_source

    assert "/login" in driver.current_url

    guardar_captura(driver, "QA02_login_incorrecto")


def test_registro_passwords_diferentes(driver, base_url):
    identificador = uuid.uuid4().hex[:8]

    driver.get(f"{base_url}/register")

    driver.find_element(
        By.ID, "username"
    ).send_keys(f"usuario_{identificador}")

    driver.find_element(
        By.ID, "email"
    ).send_keys(f"usuario_{identificador}@test.com")

    driver.find_element(
        By.ID, "password"
    ).send_keys("Password123")

    driver.find_element(
        By.ID, "confirm_password"
    ).send_keys("Password456")

    driver.find_element(
        By.CSS_SELECTOR, "button[type='submit']"
    ).click()

    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located(
            (By.CLASS_NAME, "alert")
        )
    )

    assert "no coinciden" in driver.page_source

    assert "/register" in driver.current_url

    guardar_captura(driver, "QA09_passwords_diferentes")


def test_logout_exitoso(driver, base_url):
    # Crear una cuenta de prueba
    usuario, correo, password = registrar_usuario(
        driver, base_url
    )

    WebDriverWait(driver, 10).until(
        EC.url_contains("/login")
    )

    # Iniciar sesión
    driver.find_element(By.ID, "email").send_keys(correo)
    driver.find_element(By.ID, "password").send_keys(password)

    driver.find_element(
        By.CSS_SELECTOR, "button[type='submit']"
    ).click()

    WebDriverWait(driver, 10).until(
        EC.url_to_be(f"{base_url}/")
    )

    # Cerrar sesión
    driver.get(f"{base_url}/logout")

    WebDriverWait(driver, 10).until(
        EC.url_contains("/login")
    )

    assert "/login" in driver.current_url
    assert "Has cerrado sesión correctamente." in driver.page_source

    # Comprobar que el dashboard está protegido
    driver.get(f"{base_url}/")

    WebDriverWait(driver, 10).until(
        EC.url_contains("/login")
    )

    assert "/login" in driver.current_url

    guardar_captura(driver, "QA11_logout_exitoso")


def test_registro_campos_obligatorios(driver, base_url):
    driver.get(f"{base_url}/register")

    # Intentar enviar el formulario sin completar los campos
    driver.find_element(
        By.CSS_SELECTOR, "button[type='submit']"
    ).click()

    # El navegador puede bloquear el envío por los atributos required.
    # Comprobamos que seguimos en el formulario de registro.
    assert "/register" in driver.current_url

    # Comprobar que los cuatro campos están marcados como obligatorios
    campos = [
        "username",
        "email",
        "password",
        "confirm_password"
    ]

    for campo in campos:
        elemento = driver.find_element(By.ID, campo)
        assert elemento.get_attribute("required") is not None

    guardar_captura(driver, "QA12_campos_obligatorios")

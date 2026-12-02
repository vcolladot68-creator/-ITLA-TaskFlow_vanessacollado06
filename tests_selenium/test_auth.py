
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

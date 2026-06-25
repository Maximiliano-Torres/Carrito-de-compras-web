import unittest
import mysql.connector

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TestCarrito(unittest.TestCase):

    def setUp(self):

        self.driver = webdriver.Chrome()
        self.driver.maximize_window()

        self.db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="emanuel",
            database="carrito"
        )

    def tearDown(self):

        self.driver.quit()
        self.db.close()

    def test_compra_completa(self):

        driver = self.driver

        driver.get("http://127.0.0.1:5000")

        # Agregar producto
        boton_agregar = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.ID, "agregar-tv"))
        )

        driver.execute_script(
            "arguments[0].click();",
            boton_agregar
        )

        # Verificar carrito
        titulo = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(
                (By.CLASS_NAME, "title")
            )
        )

        self.assertIn("Carrito", titulo.text)

        # Botón +
        boton_mas = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[text()='+']")
            )
        )

        driver.execute_script(
            "arguments[0].click();",
            boton_mas
        )

        # Verificar tabla
        tabla = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(
                (By.TAG_NAME, "table")
            )
        )

        self.assertIn("2", tabla.text)

        # Finalizar compra
        boton_finalizar = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    "//button[contains(text(),'Finalizar compra')]"
                )
            )
        )

        driver.execute_script(
            "arguments[0].click();",
            boton_finalizar
        )

        # Página gracias
        mensaje = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(
                (By.ID, "mensaje-compra")
            )
        )

        self.assertEqual(
            mensaje.text,
            "¡Gracias por su compra!"
        )

    def test_persistencia_agregar_producto(self):

        driver = self.driver
        cursor = self.db.cursor()

        # Limpiar carrito
        cursor.execute("DELETE FROM carrito")
        self.db.commit()

        driver.get("http://127.0.0.1:5000")

        boton = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(
                (By.ID, "agregar-tv")
            )
        )

        driver.execute_script(
            "arguments[0].click();",
            boton
        )

        # Esperar a que cargue carrito
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(
                (By.CLASS_NAME, "title")
            )
        )

        cursor.execute("""
            SELECT cantidad
            FROM carrito
            WHERE id_producto = 1
        """)

        resultado = cursor.fetchone()

        self.assertIsNotNone(
            resultado,
            "No se insertó el producto en carrito"
        )

        self.assertEqual(
            resultado[0],
            1
        )

    def test_interaccion_frontend_backend(self):

        driver = self.driver

    # Abrir página principal
        driver.get("http://127.0.0.1:5000")

    # Click en agregar Smart TV
        boton_agregar = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.ID, "agregar-tv"))
        )

        driver.execute_script(
        "arguments[0].click();",
        boton_agregar
        )

    # Verificar que Flask redirigió al carrito
        WebDriverWait(driver, 10).until(
        EC.url_contains("/carrito")
        )

        self.assertIn(
        "/carrito",
        driver.current_url
        )

    # Verificar que el producto aparece en la tabla
        tabla = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located(
            (By.TAG_NAME, "table")
        )
        )

        self.assertIn("Smart tv",tabla.text)

if __name__ == "__main__":
    unittest.main()
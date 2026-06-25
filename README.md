# Proyecto: Carrito de Compras Web

## Arquitectura elegida

Para el desarrollo del proyecto se utilizó una arquitectura cliente-servidor.

* **Frontend:** desarrollado con HTML, CSS y JavaScript para la interfaz gráfica del usuario.
* **Backend:** desarrollado en Python utilizando Flask, encargado de procesar las solicitudes del usuario y la lógica de negocio.
* **Base de datos:** MySQL, utilizada para almacenar los productos y el carrito de compras.
* **Pruebas:** Selenium y unittest para automatizar la verificación del funcionamiento de la aplicación.

---

## Tecnologías utilizadas

* HTML5
* CSS3
* JavaScript
* Python
* Flask
* MySQL
* Selenium WebDriver
* unittest

---

## Dificultades encontradas y soluciones

        Dificultades                                                Soluciones
----------------------------------------------------------------------------------------------------------------------
* Conectar la aplicación con la base de datos           * Se configuró correctamente la conexión utilizando
  MySQL.                                                  mysql.connector y se verificaron las credenciales
                                                          de acceso.
----------------------------------------------------------------------------------------------------------------------
* Agregar productos al carrito sin perder la            * Se implementaron consultas SQL para insertar y
  información.                                            actualizar la cantidad de productos en el carrito.
----------------------------------------------------------------------------------------------------------------------
* Localizar elementos de la página en Selenium.         * Se utilizaron selectores como id, name, class y
                                                          xpath, junto con WebDriverWait para esperar la
                                                         carga de los elementos antes de interactuar con ellos.
----------------------------------------------------------------------------------------------------------------------
* Evitar errores cuando la página tardaba en cargar.    * Se implementó WebDriverWait con las condiciones
                                                          esperadas (Expected Conditions) para sincronizar
                                                          las pruebas con la carga de la página.
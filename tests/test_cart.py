from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage      
from selenium.webdriver.remote.webdriver import WebDriver
from utils.reader import read_productos_json
from utils.logger import logger


def test_cart(driver: WebDriver):
    try:
        logger.info("Iniciando prueba de carrito")
        login_page = LoginPage(driver)
        inventory_page = InventoryPage(driver)
        cart_page = CartPage(driver)

        driver.get("https://www.saucedemo.com/")
        logger.info("Página de login abierta correctamente")
        login_page.login("standard_user", "secret_sauce")
        logger.info("Ingreso de credenciales realizado")

        producto = read_productos_json()[0]
        logger.info(f"Producto a agregar al carrito: {producto['nombre']} con precio {producto['precio']}")
        
    
        inventory_page.agregar_producto(producto["nombre"])
        logger.info(f"Producto '{producto['nombre']}' agregado al carrito")

        assert inventory_page.obtener_contador_carrito() == "1"
        inventory_page.ir_a_carrito()
        logger.info("Navegando al carrito")

        nombre_producto_carrito = cart_page.obtener_nombre_producto()
        precio_producto_carrito = cart_page.obtener_precio_producto()
        logger.info(f"Producto en el carrito: {nombre_producto_carrito} con precio {precio_producto_carrito}")

        assert producto["nombre"] == nombre_producto_carrito
        assert producto["precio"] == precio_producto_carrito
        logger.info("Prueba de nombre y precio del producto en el carrito exitosa")

        cart_page.eliminar_del_carrito(producto["nombre"])
        logger.info(f"Producto '{producto['nombre']}' eliminado del carrito")
        assert inventory_page.obtener_contador_carrito() == "0"
        logger.info("Prueba de eliminación del producto del carrito exitosa")

    except Exception:
        logger.exception("Error durante la prueba de carrito")
        raise
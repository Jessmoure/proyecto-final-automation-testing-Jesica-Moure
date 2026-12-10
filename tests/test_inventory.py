from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
import time
from utils.logger import logger

def test_inventory(driver):
    try:
        logger.info("Iniciando prueba de inventario")
        login_page = LoginPage(driver)
        inventory_page = InventoryPage(driver)

        driver.get("https://www.saucedemo.com/")
        logger.info("Página de login abierta correctamente")

        login_page.login("standard_user","secret_sauce")
        logger.info("Ingreso de credenciales realizado")
        time.sleep(2) 
        productos = inventory_page.obtener_productos()
        logger.info(f"Se encontraron {len(productos)} productos en la página de inventario")

        assert len(productos) > 0
        logger.info("Prueba de productos en inventario exitosa")

        assert inventory_page.obtener_nombre_primer_producto() == "Sauce Labs Backpack"
        assert inventory_page.obtener_precio_primer_producto() == "$29.99"
        logger.info("Prueba de nombre y precio del primer producto exitosa")

        assert inventory_page.menu_visible()
        logger.info("Prueba de visibilidad del menú exitosa")
        assert inventory_page.filtro_visible()
        logger.info("Prueba de visibilidad del filtro exitosa")

    except Exception:
        logger.exception("Error durante la prueba de inventario")
        raise        

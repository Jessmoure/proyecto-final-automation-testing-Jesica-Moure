from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage      
from selenium.webdriver.remote.webdriver import WebDriver
from utils.reader import read_productos_json


def test_cart(driver: WebDriver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    cart_page = CartPage(driver)

    driver.get("https://www.saucedemo.com/")
    login_page.login("standard_user", "secret_sauce")

    producto = read_productos_json()[0]
    
   
    print("\n--- DATOS DEL PRODUCTO ---")
    print(producto)
    print("--------------------------\n")

   
    inventory_page.agregar_producto(producto["nombre"])

    assert inventory_page.obtener_contador_carrito() == "1"
    inventory_page.ir_a_carrito()

    nombre_producto_carrito = cart_page.obtener_nombre_producto()
    precio_producto_carrito = cart_page.obtener_precio_producto()

    assert producto["nombre"] == nombre_producto_carrito
    assert producto["precio"] == precio_producto_carrito

    cart_page.eliminar_del_carrito(producto["nombre"])
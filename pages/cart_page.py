from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CartPage:
    def __init__(self, driver): 
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def obtener_nombre_producto(self):
        nombre_producto = self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ".inventory_item_name")))
        return nombre_producto.text

    def obtener_precio_producto(self):
        precio_producto = self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ".inventory_item_price")))
        return precio_producto.text

    def eliminar_del_carrito(self, nombre_producto):
        boton_eliminar = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, f"//div[text()='{nombre_producto}']/ancestor::div[@class='cart_item']//button"))
        )
        boton_eliminar.click()
from pages.login_page import LoginPage
import pytest
from utils.reader import read_users_csv 
from utils.logger import logger

@pytest.mark.flaky(reruns=2, reruns_delay=5)
@pytest.mark.parametrize(
        "data",read_users_csv()
)



#@pytest.mark.parametrize(
#        "usuario, password",
#        [
#            ("standard_user","secret_sauce"),
#            ("Jesica","Moure"),
#            ("admin","1234")
#
#       ])


def test_login(driver,data):
    try:

        logger.info(f"Iniciando prueba de usuario: {data['usuario']} y password: {data['password']}")
    
        login_page = LoginPage(driver)

        driver.get("https://www.saucedemo.com/")
        logger.info(f"Pagina abierta correctamente")

        login_page.login(data["usuario"], data["password"])
        logger.info(f"Ingreso de credenciales realizado")

        es_valido = str(data["tipo_usuario"]).strip().lower() == "true"
        if es_valido:
            assert "/inventory.html" in driver.current_url, "El usuario válido no pudo ingresar al inventario"
            logger.info(f"Prueba de usuario válido exitosa")
        else:
            logger.info(f"Prueba de usuario inválido: {data['usuario']}")
            assert "/inventory.html" not in driver.current_url, "El usuario inválido logró ingresar (no debería)"
            error = login_page.obtener_mensaje_error()
            assert "Epic sadface" in error, f"El mensaje de error no fue el esperado: {error}"
    except Exception:
        logger.exception(f"Error durante la prueba de login de usuario")
        raise    
import requests
from utils.logger import logger
import pytest_check as check

def test_obtener_usuario(base_url, headers):
    try:
        logger.info("Iniciando prueba para obtener usuario")
        url = f"{base_url}/users/2"
            
        response = requests.get(url, headers=headers,verify=False)
        if response.status_code == 200:
            assert response.status_code == 200
        logger.info("Prueba de obtención de usuario exitosa")


        codigo = response.status_code
        assert codigo == 200, f"Error: Código de estado {codigo}. No se pudo obtener el usuario."
        logger.info("Prueba de código de estado exitosa")
    

        assert "application/json" in response.headers.get("Content-Type", ""), "Error: La respuesta no es JSON."
        logger.info("Prueba de tipo de contenido exitosa")

        data = response.json()
        logger.info(f"Datos obtenidos del usuario: {data}")
        
        assert isinstance(data, dict), "Error: La respuesta no es un diccionario."
        logger.info("Prueba de tipo de dato exitosa")
        assert "data" in data, "Error: La clave 'data' no está presente en la respuesta."
        logger.info("Clave 'data' presente en la respuesta")
        assert isinstance (data["data"], dict), "Error: La clave 'data' no es un diccionario."
        logger.info("Prueba de tipo de dato en 'data' exitosa")

        assert "id" in data["data"], "Error: La clave 'id' no está presente en la respuesta."
        assert "email" in data["data"], "Error: La clave 'email' no está presente en la respuesta."
        assert "first_name" in data["data"], "Error: La clave 'first_name' no está presente en la respuesta."
        assert "last_name" in data["data"], "Error: La clave 'last_name' no está presente en la respuesta."
        logger.info("Claves 'id', 'email', 'first_name' y 'last_name' presentes en la respuesta")


        assert data["data"]["id"] == 2, f"Error: El ID del usuario no es 2, es {data['data']['id']}."       
        assert data["data"]["email"] == "janet.weaver@reqres.in", f"Error: El email del usuario no es el esperado."
        logger.info("Prueba de valores de 'id' y 'email' exitosa")

        assert response.elapsed.total_seconds() < 2, f"Error: La respuesta tardó demasiado tiempo ({response.elapsed.total_seconds()} segundos)."
        logger.info("Prueba de tiempo de respuesta exitosa")

    except Exception:
        logger.exception("Error durante la prueba de obtención de usuario")
        raise

def test_crear_usuario(base_url, headers):
    try:
        logger.info("Iniciando prueba para crear usuario")
        url = f"{base_url}/users"
        
        response = requests.post(url, headers=headers, json={
            "email": "jesicamoure1@gmail.com",
            "first_name": "Jesica",
            "last_name": "Moure",
            "job": "QA Engineer"
        })
        logger.info(f"Respuesta de creación de usuario: {response.json()}")
        assert response.status_code == 201, f"Error: Código de estado {response.status

        usuario = {
            "email": "jesicamoure1@gmail.com",
            "first_name": "Jesica",
            "last_name": "Moure",
            "job": "QA Engineer"
            }
        logger.info(f"Datos del usuario a crear: {usuario}")

        response = requests.post(url, headers=headers, json=usuario)
        logger.info(f"Respuesta de creación de usuario: {response.json()}")

        assert response.status_code == 201, f"Error: Código de estado {response.status_code}. No se pudo crear el usuario."
        logger.info("Prueba de creación de usuario exitosa")

        assert "application/json" in response.headers.get("Content-Type", ""), "Error: La respuesta no es JSON."
        logger.info("Prueba de tipo de contenido exitosa")

        data = response.json()
        check.is_in(mail, data, dict, "Error: La respuesta no es un diccionario.")
        check.is_in(first_name, data, "Error: La clave 'data' no está presente en la respuesta.")
        check.is_in(last_name, data, "Error: La clave 'data' no está presente en la respuesta.")
        check.is_in(id, data, "Error: La clave 'data' no está presente en la respuesta.")
       # assert "email" in data, "Error: La clave 'email' no está presente en la respuesta."
        #assert "first_name" in data, "Error: La clave 'first_name' no está presente en la respuesta."
        #assert "last_name" in data, "Error: La clave 'last_name' no está presente en la respuesta." 
        #assert "id" in data, "Error: La clave 'id' no está presente en la respuesta."
        logger.info("Prueba de campos del usuario exitosa")

        assert data["email"] == usuario["email"], f"Error: El email del usuario no es el esperado."
        assert data["first_name"] == usuario["first_name"], f"Error: El nombre del usuario no es el esperado."
        assert data["last_name"] == usuario["last_name"], f"Error: El apellido del usuario no es el esperado."
        logger.info("Prueba de valores del usuario exitosa")
        check.equal(data["email"], usuario["email"], f"Error: El email del usuario no es el esperado.")
        check.equal(data["first_name"], usuario["first_name"], f"Error: El nombre del usuario no es el esperado.")
        check.equal(data["last_name"], usuario["last_name"], f"Error: El apellido del usuario no es el esperado.")
        check.equal(data["id"], usuario["id"], f"Error: El ID del usuario no es el esperado.")
        
    except Exception:
        logger.exception("Error durante la prueba de creación de usuario")
        raise

def test_eliminar_usuario(base_url, headers):
    try:
        logger.info("Iniciando prueba para eliminar usuario")
        url = f"{base_url}/users/2"

        response = requests.delete(url, headers=headers)
        logger.info(f"Respuesta de eliminación de usuario: {response.status_code}")

        assert response.status_code == 204, f"Error: Código de estado {response.status_code}. No se pudo eliminar el usuario."
        logger.info("Prueba de eliminación de usuario exitosa")
    
        url = f"{base_url}/users/2"
        logger.info(f"Verificando que el usuario ha sido eliminado con la URL: {url}")

        response = requests.delete(url, headers=headers)

        assert response.status_code == 204, f"Error: Código de estado {response.status_code}. No se pudo eliminar el usuario."
        logger.info("Prueba de verificación de eliminación de usuario exitosa")

        assert response.text == "", "Error: La respuesta no está vacía después de eliminar el usuario."
        logger.info("Prueba de contenido de respuesta vacía exitosa")

        assert "Content-Type" not in response.headers, "Error: La respuesta tiene un encabezado 'Content-Type' después de eliminar el usuario."
        logger.info("Prueba de encabezados de respuesta exitosa")

        assert len(response.content) == 0, "Error: La respuesta no está vacía después de eliminar el usuario."
        logger.info("Prueba de contenido de respuesta exitosa")

        assert response.elapsed.total_seconds() < 2, f"Error: La respuesta tardó demasiado tiempo ({response.elapsed.total_seconds()} segundos)."
        logger.info("Prueba de tiempo de respuesta exitosa")

    except Exception:
        logger.exception("Error durante la prueba de eliminación de usuario")
        raise
        
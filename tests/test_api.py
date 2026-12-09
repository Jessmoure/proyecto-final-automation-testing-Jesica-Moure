import requests

def test_obtener_usuario(base_url, headers):
    url = f"{base_url}/users/2"
         
    response = requests.get(url, headers=headers,verify=False)
    if response.status_code == 200:
        assert response.status_code == 200

    codigo = response.status_code
    assert codigo == 200, f"Error: Código de estado {codigo}. No se pudo obtener el usuario."

   

    assert "application/json" in response.headers.get("Content-Type", ""), "Error: La respuesta no es JSON."

    data = response.json()

    assert isinstance(data, dict), "Error: La respuesta no es un diccionario."
    assert "data" in data, "Error: La clave 'data' no está presente en la respuesta."
    assert isinstance (data["data"], dict), "Error: La clave 'data' no es un diccionario."

    assert "id" in data["data"], "Error: La clave 'id' no está presente en la respuesta."
    assert "email" in data["data"], "Error: La clave 'email' no está presente en la respuesta."
    assert "first_name" in data["data"], "Error: La clave 'first_name' no está presente en la respuesta."
    assert "last_name" in data["data"], "Error: La clave 'last_name' no está presente en la respuesta."


    assert data["data"]["id"] == 2, f"Error: El ID del usuario no es 2, es {data['data']['id']}."       
    assert data["data"]["email"] == "janet.weaver@reqres.in", f"Error: El email del usuario no es el esperado."

    assert response.elapsed.total_seconds() < 2, f"Error: La respuesta tardó demasiado tiempo ({response.elapsed.total_seconds()} segundos)."
()

def test_crear_usuario(base_url, headers):
    url = f"{base_url}/users"
    
    response = requests.post(url, headers=headers, json={
        "email": "jesicamoure1@gmail.com",
        "first_name": "Jesica",
        "last_name": "Moure",
        "job": "QA Engineer"
    })

    usuario = {
        "email": "jesicamoure1@gmail.com",
        "first_name": "Jesica",
        "last_name": "Moure",
        "job": "QA Engineer"
        }

    response = requests.post(url, headers=headers, json=usuario)

    assert response.status_code == 201, f"Error: Código de estado {response.status_code}. No se pudo crear el usuario."

    assert "application/json" in response.headers.get("Content-Type", ""), "Error: La respuesta no es JSON."

    data = response.json()
    assert "email" in data, "Error: La clave 'email' no está presente en la respuesta."
    assert "first_name" in data, "Error: La clave 'first_name' no está presente en la respuesta."
    assert "last_name" in data, "Error: La clave 'last_name' no está presente en la respuesta." 
    assert "id" in data, "Error: La clave 'id' no está presente en la respuesta."

    assert data["email"] == usuario["email"], f"Error: El email del usuario no es el esperado."
    assert data["first_name"] == usuario["first_name"], f"Error: El nombre del usuario no es el esperado."
    assert data["last_name"] == usuario["last_name"], f"Error: El apellido del usuario no es el esperado."


def test_eliminar_usuario(base_url, headers):
    url = f"{base_url}/users/2"

    response = requests.delete(url, headers=headers)

    assert response.status_code == 204, f"Error: Código de estado {response.status_code}. No se pudo eliminar el usuario."

    assert response.text == "", "Error: La respuesta no está vacía después de eliminar el usuario."

    assert "Content-Type" not in response.headers, "Error: La respuesta tiene un encabezado 'Content-Type' después de eliminar el usuario."

    assert len(response.content) == 0, "Error: La respuesta no está vacía después de eliminar el usuario."

    assert response.elapsed.total_seconds() < 2, f"Error: La respuesta tardó demasiado tiempo ({response.elapsed.total_seconds()} segundos)."
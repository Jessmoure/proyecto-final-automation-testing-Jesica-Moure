Feature: Inicio de sesion

    Scenario: Inicio de sesion exitoso
        Given que el usuario se encuentra en la pagina de login
        When ingresa en los campos de datos "standard_user" y "secret_sauce"
        and hace click en el boton de login
        Then el usuario deberia ser redirigido a la pagina de inventario
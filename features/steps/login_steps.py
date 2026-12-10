from behave import given, when, then
from pages.login_page import LoginPage

@given('que el usuario se encuentra en la pagina de login')
def step_usuario_en_el_login(context):
    context.login_page = LoginPage(context.driver)
    context.login_page.abrir_pagina()  # Usa el método de tu Page Object

@when('ingresa en los campos de datos "{usuario}" y "{password}"')
def step_ingresar_credenciales(context, usuario, password):
    context.login_page.ingresar_usuario(usuario)
    context.login_page.ingresar_password(password)

@when('hace click en el boton de login')
def step_click_login(context):
    context.login_page.hacer_click_login()  # ¡Aquí van los paréntesis!

@then('el usuario deberia ser redirigido a la pagina de inventario')
def step_validar_login_exitoso(context):
    assert "/inventory.html" in context.driver.current_url
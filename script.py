from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.firefox.options import Options
import time
import random
from docx import Document

profile_path = "/home/arley/.mozilla/firefox/gaa5fs3e.default-release/"

options = Options()
options.profile = profile_path

# Inicializar navegador Firefox (geckodriver debe estar en PATH)
driver = webdriver.Firefox(options=options)

ruta_word = "Biblia.docx"  # Cambia por la ruta a tu archivo Word
numero = "+573#########"     # Número del destinatario con código internacional

# Leer párrafos del archivo Word
doc = Document(ruta_word)
mensajes = [p.text for p in doc.paragraphs if p.text.strip() != ""]

def enviar_mensaje(numero, texto):
    url = f"https://web.whatsapp.com/send?phone={numero}&text={texto}"
    driver.get(url)
    time.sleep(10)  # Esperar carga de WhatsApp Web y escaneo QR si es necesario

    caja = driver.find_element(By.XPATH, '//div[@contenteditable="true"][@data-tab="10"]')
    caja.send_keys(Keys.ENTER)

for mensaje in mensajes:
    enviar_mensaje(numero, mensaje)
    intervalo = random.randint(10, 40)
    print(f"Mensaje enviado: {mensaje}\nEsperando {intervalo} segundos...")
    time.sleep(intervalo)

driver.close()
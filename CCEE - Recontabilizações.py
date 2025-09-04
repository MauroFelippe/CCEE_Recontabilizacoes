from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import os
import urllib3
import time
import re
import pyautogui
 
# Desativar avisos SSL do urllib3
urllib3.disable_warnings()
 
# Configuração para o WebDriver não fechar automaticamente
options = webdriver.ChromeOptions()
options.add_experimental_option("detach", True)
 
# Ignorar verificação SSL ao instalar o driver do Chrome
os.environ['WDM_SSL_VERIFY'] = '0'
 
# Inicialização do WebDriver
service = Service(ChromeDriverManager().install())
navegador = webdriver.Chrome(options=options, service=service)
navegador.maximize_window()
 
# Acessa a página inicial
navegador.get('https://sso.ccee.org.br/realms/sso-ccee/protocol/saml?SAMLRequest=hZJfS8MwFMW%2FSsl7%2F1i3uoa1sLYrDKaMTX3wRWK8c4E2qbnp1G9v0jHdQOZT4OQc7vndZIqsbTo6681OruG9BzTeZ9tIpMNFRnotqWIokErWAlLD6WZ2u6RxENFOK6O4ashJ5HKCIYI2QkniLaqMPCdJlMbzm2hSJUlRltf1PC2qup4UV3VRJ1VKvEfQaP0ZsXEbQuxhIdEwaawUxSM%2FSv14fH%2BV0NGYRqMn4lWWQUhmhtTOmA5pGCKqgHOAQOm34EWHGljTopN9J4dHlNAxEK9UEsGNuATDDybKe63t6Yu2awQXhni10hyGnWZkyxoE13xl4cUefpTZcRduWN%2BC3oDeCw4P6%2BVvb9WBZpydl2%2BhaZQMO4VmDdi5GiSfuuZ0WJDO%2F4pNw1PH9PDwd5ZqUa2ULf7larfsH2iniFd%2FO1ip0UyisPAWx3b6KO1ejUU0ugcS5oeR598r%2FwY%3D&RelayState=https%3A%2F%2Foperacao.ccee.org.br%2F&SigAlg=http%3A%2F%2Fwww.w3.org%2F2001%2F04%2Fxmldsig-more%23rsa-sha256&Signature=C%2F%2Boq0BEoYsMMJIhHeSHfszfERDqTjqmc0iaD0hQLk8S4vk8CQCD1cfbZ7CxHeTReupek%2B62r9lfqTqqmypn%2BGi1isV%2BsxEppcDgTrI9adnICzVcEPyyknSJITPxXUc4XodGtJvIxKfREaRDjlvKy7qVoHSU%2FeRUKdRNNRnLcaD%2B1Tup6%2Fd0T6nSzWbdZb1%2Bh5HaqDmithig6JdNPTk74cMP%2BNXSiQzurv7w7uVYlu2x2wHQheaiCB7Ab02w%2BqQEyn%2FTttg8tdmlxbSkgr8uaR8LPrKeE1%2FclJc8Qpjc0GfXJhhkKm%2Fn8OP1gOeW4pVMg6KcOeu3LCaITHCc2nMRow%3D%3D')
time.sleep(5)
original_window = navegador.current_window_handle
navegador.find_element('xpath', '//*[@id="mat-input-0"]').send_keys('mauro2000')
navegador.find_element('xpath', '//*[@id="INPUT"]').send_keys('Maur@41234')
time.sleep(2)
navegador.find_element('xpath', '//*[@id="kc-login"]').click()
time.sleep(10)
navegador.find_element('xpath', '//*[@id="kc-token-escolha-form"]/div[1]/div[2]/ul/li[1]/button').click()
 
# Abre uma nova aba para o Outlook
navegador.execute_script("window.open('');")
time.sleep(1)
 
# Alterna para a nova aba e acessa o Outlook
new_window = [window for window in navegador.window_handles if window != original_window][0]
navegador.switch_to.window(new_window)
navegador.get('https://outlook.office.com/mail/')
time.sleep(5)
navegador.find_element('xpath', '//*[@id="i0116"]').send_keys('mauro.junior2@light.com.br')
navegador.find_element('xpath', '//*[@id="idSIButton9"]').click()
time.sleep(5)
navegador.find_element('xpath', '//*[@id="i0118"]').send_keys('Maur@412345')
navegador.find_element('xpath', '//*[@id="idSIButton9"]').click()
time.sleep(5)
navegador.find_element('xpath', '//*[@id="idBtn_Back"]').click()
time.sleep(10)
 
# Mover o cursor para a posição e clicar
pyautogui.moveTo(420, 352)
pyautogui.click()
time.sleep(10)
 
# Mover o cursor para a posição e clicar duas vezes no código
pyautogui.moveTo(869, 491)
pyautogui.doubleClick()
time.sleep(3)
pyautogui.hotkey('ctrl', 'c')
time.sleep(3)
pyautogui.hotkey('ctrl', 'w')  # Fecha a aba atual (Outlook)
navegador.switch_to.window(original_window)  # Retorna à janela original
pyautogui.hotkey('ctrl', 'v')
time.sleep(3)
navegador.find_element('xpath', '//*[@id="kc-form-buttons"]/input').click()
time.sleep(10)
pyautogui.press('f5')
 
# Navegação dentro do site acessando DRI
time.sleep(10)
navegador.find_element('xpath', '/html/body/cpit-app/fx-app-shell/div/div/header/mat-toolbar/button/span/mat-icon').click()
time.sleep(3)
navegador.find_element('xpath', '/html/body/cpit-app/fx-app-shell/div/div/mat-sidenav-container/mat-sidenav/div/cpit-menu/fx-menu-section/mat-nav-list/fx-menu-tree[2]/mat-tree/mat-tree-node[4]/button/span/span').click()
time.sleep(3)
navegador.find_element('xpath', '/html/body/cpit-app/fx-app-shell/div/div/mat-sidenav-container/mat-sidenav/div/cpit-menu/fx-menu-section/mat-nav-list/fx-menu-tree[2]/mat-tree/mat-tree-node[6]/a/span').click()

# Navegação dentro do DRI
time.sleep(5)
pyautogui.moveTo(1051, 211)
time.sleep(3)
pyautogui.moveTo(783, 211)
pyautogui.click()

# Passo a passo do projeto

# Passo 1: Importar a base de produtos e bibliotecas
import pandas as pd
tabela = pd.read_csv("./data/produtos.csv")
print(f"{len(tabela)} produtos carregados com sucesso.")
print(tabela.head())

import pyautogui
pyautogui.FAILSAFE = True
import time

pyautogui.PAUSE = 3.0

# Passo 2: Entrar no sistema da empresa 
# abrir o navegador (chrome)
pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")

# entrar no link 
pyautogui.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login")
pyautogui.press("enter")

time.sleep(5)

# fazer login
pyautogui.click(x=638, y=373)
pyautogui.write("pythonimpressionador@gmail.com")
pyautogui.press("tab")
pyautogui.write("123abc")
pyautogui.click(x=679, y=538)
time.sleep(3)

# Passo 3: Cadastrar um produto
for linha in tabela.index:
    # clicar no campo de código
    pyautogui.click(x=455, y=257)
    # pegar da tabela o valor do campo que quer preencher
    codigo = tabela.loc[linha, "codigo"]
    # preencher o campo
    pyautogui.write(str(codigo))
    # passar para o proximo campo
    pyautogui.press("tab")
    # preencher o campo
    pyautogui.write(str(tabela.loc[linha, "marca"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "tipo"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "categoria"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "preco_unitario"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "custo"]))
    pyautogui.press("tab")
    # verificar se a informação de observação não está vazia
    obs = tabela.loc[linha, "obs"]
    if not pd.isna(obs):
        pyautogui.write(str(tabela.loc[linha, "obs"]))
    pyautogui.press("tab")
    # cadastra o produto (botao enviar)
    pyautogui.press("enter")
    # dar scroll de tudo pra cima
    pyautogui.scroll(5000)
    # Passo 5: Repetir o processo de cadastro até o fim

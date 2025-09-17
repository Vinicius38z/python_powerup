import pyautogui
import time

pyautogui.PAUSE = 0.5 # Todo o sistema vai ter um delay de 0.5 segundos para executar cada comando

# Passo 1 - Entrar no sistema da empresa

pyautogui.press("win")
pyautogui.write("opera")
pyautogui.press("enter")
pyautogui.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login")
pyautogui.press("enter")

time.sleep(3)  # Vai esperar 3 segundos depois de executar o ultimo comando
# Passo 2 - Fazer login
pyautogui.click(x=672, y=398)
pyautogui.write("viniciusy@gmail.com")
pyautogui.press("tab")
pyautogui.write("minhasenhasupersecreta")
pyautogui.press("tab")
pyautogui.press("enter")
time.sleep(3)
# Passo 3 - Importar a base de dados
import pandas

tabela = pandas.read_csv("produtos.csv")
print(tabela)


# Passo 4 - Cadastrar um produto
for linha in tabela.index: # Para cada linha da minha tabela
    pyautogui.click(x=574, y=279)

    codigo = tabela.loc[linha, "codigo"]
    pyautogui.write(codigo)

    pyautogui.press("tab")
    marca = tabela.loc[linha, "marca"]
    pyautogui.write(marca)

    pyautogui.press("tab")
    tipo = tabela.loc[linha, "tipo"]
    pyautogui.write(tipo)

    pyautogui.press("tab")
    categoria = str(tabela.loc[linha, "categoria"])
    pyautogui.write(categoria)

    pyautogui.press("tab")
    preco_unitario = str(tabela.loc[linha, "preco_unitario"])
    pyautogui.write(preco_unitario)

    pyautogui.press("tab")
    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write(custo)

    pyautogui.press("tab")
    obs = str(tabela.loc[linha, 'obs'])
    if obs != 'nan':
        pyautogui.write(obs)

    pyautogui.press("tab")
    pyautogui.press("enter")

    pyautogui.scroll(10000)
# Passo 5 - Repetir para todos os produtos
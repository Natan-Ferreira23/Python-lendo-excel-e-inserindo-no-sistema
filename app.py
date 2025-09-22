import openpyxl
import pyautogui
import customtkinter as ctk
import time 



print("Aguardando 5 segundos antes de executar .... ")
time.sleep(2)

workbook = openpyxl.load_workbook('vendas_de_produtos.xlsx')
vendas_sheet = workbook['vendas']

for linha in vendas_sheet.iter_rows(min_row = 2):

    if linha[0].value is None or linha[0].value == "":
        print("Célula vazia encontrada. Encerrando o programa.")
        break  # ou use exit() para encerrar imediatamente
    
    pyautogui.click(893,350, duration=0.5)
    pyautogui.write(linha[0].value)    
    pyautogui.click(893,447, duration=0.5)
    pyautogui.write(linha[1].value) 
    pyautogui.click(893,552, duration=0.5)
    pyautogui.write(str(linha[2].value)) 
    pyautogui.click(893,650, duration=0.5)
    pyautogui.write(linha[3].value) 

    pyautogui.click(960,728, duration=0.5)
    pyautogui.click(956,606, duration=0.5)

    

import numpy as np
import cv2 as cv
import matplotlib.pyplot as plt
import math as mt

'''
No lugar de posicao é só colocar "esquerda", "direita" ou "centro".

Ass.: Relaxa :) ...
'''

def grade_weibel_automatica(posicao,imagem):
    
    img = cv.imread(imagem)
    preto = (0,0,0)
    vermelho = (255,0,0)
    azul = (0,0,255)
    branco = (255,255,255)
    
    z = int(img.shape[0]//12.12)
    
    h = int(12.12*z) # altura da grade
    l = int(12*z)    # largura da grade
    
    b = int((3/4)*z)
    
    qt = int(11*z)
    
    x = int((z/2)*mt.sqrt(3))
    
    y = int((h - 13*x)/2)
    
    linha = (img.shape[0] - h)//2
    
    if posicao == "direita":
        coluna = 1
        
    if posicao == "esquerda":
        m1 = img.shape[1]
        m2 = l
        coluna = m1 - m2 - 1
        
    if posicao == "centro":
        m1 = img.shape[1] // 2
        m2 = l // 2
        coluna = m1 - m2
    
    a = int(0)
    n = b + qt
    while n != l:
        n = b + qt + int(z/4) + a
        retorno = int(z/4) + a
        a = a + 1
        
    for j in range(0,14,2):
        for i in range(0,6): 
            img[linha + x*j + y, coluna + 1 + b + 2*i*z:coluna + b + (2*i+1)*z - 1] = azul # Só enfeite
            img[linha + x*j + y, coluna + b + 2*i*z] = vermelho
            img[linha + x*j + y, coluna + b + (2*i+1)*z] = vermelho
            
    for j in range(1,14,2):
        for i in range(0,6):
            img[linha + x*j + y, coluna + 1 + retorno + 2*i*z:coluna + retorno + (2*i+1)*z - 1] = azul # Só enfeite
            img[linha + x*j + y, coluna + retorno + 2*i*z] = vermelho
            img[linha + x*j + y, coluna + retorno + (2*i+1)*z] = vermelho
            
    # Linhas horizontais.
    
    img[linha     ,coluna:coluna + l] = preto
    img[linha +  h,coluna:coluna + l] = preto
    
    # Linhas verticais.
    
    img[linha:linha + h,coluna] = preto
    img[linha:linha + h,coluna + l] = preto
        
    return aumenta_figura(img)

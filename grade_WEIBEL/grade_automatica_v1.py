import numpy as np
import cv2 as cv
import matplotlib.pyplot as plt
import math as mt

"""
Nessa script é apresentado um modelo inicial para automatização da grade de Weibel, composta por 168 pontos. 
Mesmo que cada ponto é um 1 pixel da imagem, acredito que pode gerar um gerar um erro. 
Depois eu vou editar um pouco mais para melhorar esse tipo de coisa.
"""

def aumenta_figura(img):
    fig = plt.figure(figsize=(15,15))
    ax = fig.add_subplot(111)
    ax.imshow(img,cmap='gray')

def grade_weibel_automatica(linha,coluna,imagem):
    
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
    
    img[linha    ,coluna:coluna + l] = preto
    img[linha +  h,coluna:coluna + l] = preto
    
    # Linhas verticais.
    
    img[linha:linha + h,coluna] = preto
    img[linha:linha + h,coluna + l] = preto
        
    return aumenta_figura(img)

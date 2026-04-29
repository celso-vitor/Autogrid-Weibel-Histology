import numpy as np
import cv2 as cv
import matplotlib.pyplot as plt

def aumenta_figura(img):
    fig = plt.figure(figsize=(15,15))
    ax = fig.add_subplot(111)
    ax.imshow(img,cmap='gray')
    
def grade_weibel(linha,coluna,imagem):
    
    img = cv.imread(imagem)
    preto = (0,0,0)
    vermelho = (255,0,0)
    azul = (0,0,255)
    
    z = int(img.shape[0]//12.12)
    
    h = int(12.12*z) # altura da grade
    l = int(12*z)    # largura da grade
    
    #Condições para que grade fique somente no limite da imagem.
    
    if linha + h >= img.shape[0]:
        print('Error: Grade de Weibel não cabe na imagem.')
        print('-----  Escolha outra linha para iniciar a grade.')
    if coluna + l >= img.shape[1]:
        print('Error: Grade de Weibel não cabe na imagem.')
        print('-----  Escolha outra coluna para iniciar a grade.')
    if linha + h >= img.shape[0] and coluna + l >= img.shape[1]:
        print('Error: Grade de Weibel não cabe na imagem.')
        print('-----  Escolha outra coluna e outra linha para iniciar a grade.')
        
    # Agora, o código responsável por fazer as bordas da grade.
    
    # Linhas horizontais.
    
    img[linha    ,coluna:coluna + l] = preto
    img[linha +  h,coluna:coluna + l] = preto
    
    # Linhas verticais.
    
    img[linha:linha + h,coluna] = preto
    img[linha:linha + h,coluna + l] = preto
    
    # Aqui começa a Grade de Weibel.
    
    img[linha:linha + h,coluna + z*3//4 + 1] = azul
    
    for i in range(1,12):
        img[linha:linha + h,coluna + z*3//4 + 1 + i*z] = azul
        
    img[linha + 34,coluna:coluna + l] = vermelho 

    for i in range(1,14):
        img[linha + 34 + i*74,coluna:coluna + l] = vermelho
    
    return aumenta_figura(img)
    

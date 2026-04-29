# -*- coding: utf-8 -*-
"""
Created on Sat Dec  4 13:29:11 2021

@author: sergi
"""

import numpy as np
import cv2 as cv
import matplotlib.pyplot as plt
from skimage.filters import laplace
from skimage.morphology import area_closing
from skimage.morphology import area_opening
from PIL import Image, ImageDraw, ImageFont
from collections import Counter
import numpy as np
import skimage.morphology as mm
from scipy import ndimage
from skimage.segmentation import flood, flood_fill

img1 = cv.imread('teste4.jpg')


# recebe uma imagem e separa os canais
def separa_canais(img):
    c_azul = img[:,:,2]
    c_verde = img[:,:,1]
    c_vermelho = img[:,:,0]
    return c_azul, c_verde, c_vermelho

# recebe uma imagem e marca a borda
def borda(img):
    i, j = img.shape[0], img.shape[1]
    #borda superior e inferior
    img[0:10,0:j] = 0
    img[i-10:i,0:j] = 0
    #borda esquerda e direita
    img[0:i,0:10] = 0
    img[0:i,j-10:j] = 0    
    return img

# recebe uma imagem e marca a borda entre epitelios
def borda_inteligente(img):
    tam_i, tam_j = img.shape[0], img.shape[1] 

    #marca se dentro for True    
    #borda superior
    i,j = 0,0
    if(img[0,0] == 255):
        dentro = False
    else:
        dentro = True
    while j < tam_j:         
        #pula o epitelio
        while(j < tam_j and img[0][j] == 0):
            j += 1
            #saiu do epitelio marca como not
            if(img[0][j] == 0 and img[0][j+1] == 255):
                dentro = not(dentro)   
        # marca como preto
        if(img[0][j] == 255 and dentro == True):
            img[0:10,j] = 0        

        j += 1     
        

    #borda inferior
    i,j = 0,0
    if(img[tam_i-1,0] == 255):
        dentro = False
    else:
        dentro = True
    while j < tam_j:         
        #pula o epitelio
        while(j < tam_j and img[tam_i-1][j] == 0):
            j += 1
            #saiu do epitelio marca como not
            if(img[tam_i-1][j] == 0 and img[tam_i-1][j+1] == 255):
                dentro = not(dentro)   
        # marca como preto
        if(img[tam_i-1][j] == 255 and dentro == True):
            img[tam_i-10:tam_i,j] = 0        

        j += 1        

    #falha com teste3
    #borda esquerda
    i,j = 0,0
    if(img[0,0] == 255):
        dentro = False
    else:
        dentro = True
    while i < tam_i:         
        #pula o epitelio
        while(i < tam_i and img[i][0] == 0):
            i += 1
            #saiu do epitelio marca como not
            if(img[i][0] == 0 and img[i+1][0] == 255):
                dentro = not(dentro)   
        # marca como preto
        if(img[i][0] == 255 and dentro == True):
            img[i,0:10] = 0        

        i += 1                 
    """           
    img[0:10,0:tam_j] = 0
    img[tam_i-10:tam_i,0:tam_j] = 0
    
    
    #borda esquerda e direita
    img[0:tam_i,0:10] = 0
    img[0:tam_i,tam_j-10:tam_j] = 0 
    """
    return img





    

# epitelio binario para cinza 127        
def marca_epitelio2(img):
    tam_i, tam_j = img.shape[0], img.shape[1]
    for i in range(tam_i):
        for j in range(tam_j):
            if(img[i][j] == 0):
                img[i][j] = 127
    return img        

#tentativa1
def marca_dentro(img):
    tam_i, tam_j = img.shape[0], img.shape[1]
    i,j = 0,0
    #cor fora = 35
    #cor dentro = 0
    
    #analise na horizontal
    while i < tam_i:
        dentro = False        
        j = 0
        while j < tam_j: 
            
            if(img[i][j] == 127 and img):
                dentro = not(dentro)
                #pula o epitelio
                while(j < tam_j and img[i][j] == 127):
                    j += 1
            if(j < tam_j and dentro == True):
                img[i][j] = 35
            j += 1
        i += 1
        
        
    return img                
 
 

# marca os pontos clicados   
pontos = [] 
def click_event(event, x, y, flags, params):
    # checking for left mouse clicks
    if event == cv.EVENT_LBUTTONDOWN:
 
        # displaying the coordinates
        # on the Shell
        print(x, ' ', y)
        pontos.append([x,y])
        # displaying the coordinates
        # on the image window
        font = cv.FONT_HERSHEY_SIMPLEX
        cv.putText(img1, str(x) + ',' +
                    str(y), (x,y), font,
                    1, (255, 0, 0), 2)
        cv.imshow('image', img1)
 
    # checking for right mouse clicks    
    if event==cv.EVENT_RBUTTONDOWN:
        return

 
        
                


# separa os canais
c_azul, c_verde, c_vermelho = separa_canais(img1)
_,binario1 = cv.threshold(c_verde,85,255,cv.THRESH_BINARY)
#binario1 = mm.area_opening(binario1,2000)
#binario1 = mm.binary_opening(binario1,)
#binario1 = mm.area_closing(binario1,2000)
img1 = cv.resize(img1, (0,0), fx=0.5, fy=0.5)


Bc = np.array([[0,1,0],[1,1,1],[0,1,0]])
B = mm.disk(15)
ero = mm.dilation(binario1,selem=B)
abe = np.int32(mm.reconstruction(ero,binario1, method='erosion', selem=Bc))

Bc = np.array([[0,1,0],[1,1,1],[0,1,0]])
B = mm.disk(15)
ero = mm.erosion(abe,selem=B)
abe = np.int32(mm.reconstruction(ero,abe, method='dilation', selem=Bc))
 
img_m = marca_epitelio2(abe)

# displaying the image
cv.imshow('image', img1)
 
# setting mouse handler for the image
# and calling the click_event() function
cv.setMouseCallback('image', click_event)
 
# wait for a key to be pressed to exit
cv.waitKey(0)
 
# close the window
cv.destroyAllWindows()

for i in pontos:
    img_m = flood_fill(img_m,(i[1]*2,i[0]*2),50)





plt.imshow(img_m, cmap = 'gray')

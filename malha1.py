# -*- coding: utf-8 -*-
"""
Created on Mon Nov 22 19:12:23 2021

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
"""
img = cv.imread('Controle/1.jpg')
img = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
new_image = cv.Laplacian(img,cv.CV_64F)
dst = cv.Laplacian(img, cv.CV_16S, ksize=3)
#abs_dst = cv.convertScaleAbs(dst)

oi = laplace(img,ksize=50)
td = laplace(img,ksize=100)


#c_vermelho = laplace[:,:,0]
#c_verde = laplace[:,:,1]
#cazul = laplace[:,:,2]

#,binario = cv.threshold(, 127, 255, cv.THRESH_BINARY)

#plt.imshow(img, cmap = 'gray')
plt.imshow(img - dst  ,cmap='gray')
#plt.imshow(img, cmap = 'gray')

"""
# importa a imagem 
img = cv.imread('cinza.jpg') #79 #193 #169
back = cv.imread('cinza.jpg') 
back = cv.cvtColor(back, cv.COLOR_RGB2GRAY)

#deixa o fundo 
for i in range(955):
    for j in range(1279):
        back[i,j] = 255
back = cv.cvtColor(back, cv.COLOR_GRAY2RGB)

#malha
for i in range(200,955,80):
    for j in range(100,1279,80):
        back[i:i+10,j:j+10] = [0,255,255]
        
#binariza        
c_azul = img[:,:,2]
c_verde = img[:,:,1]
c_vermelho = img[:,:,0]
#_,binario = cv.threshold(img,127,255,cv.THRESHBINARY)
_,binario1 = cv.threshold(c_verde,127,255,cv.THRESH_BINARY_INV)    

total_pontos = []
epitelio = 0
resto = 0
for i in range(200,955,80):
    for j in range(100,1279,80):
        aux_i = img[i:i+10,j:j+10]
        cont1 = np.count_nonzero(np.logical_and(aux_i>=70, aux_i<=120))        
        cont2 = np.count_nonzero(np.logical_and(aux_i>=180, aux_i<=200))
        cont3 = np.count_nonzero(np.logical_and(aux_i>=155, aux_i<=175))
        
        if max(cont1, cont2, cont3) == cont1:            
            back[i:i+10,j:j+10] = [255,0,255]
        elif max(cont1, cont2, cont3) == cont2:
            back[i:i+10,j:j+10] = [255,255,0]
        elif max(cont1, cont2, cont3) == cont3:
            back[i:i+10,j:j+10] = [0,255,255]

        
img = cv.cvtColor(img, cv.COLOR_BGR2RGB)

#img_c = cv.cvtColor(img, cv.COLOR_RGB2GRAY)

#img =cv.cvtColor(img, cv.COLOR_RGB2HSV)

#img = cv.cvtColor(img, cv.COLOR_RGB2HLS)
print("chegou")
#binario1 = area_opening(binario1, area_threshold=256, connectivity=1, parent=None, tree_traverser=None)

binario1 = cv.cvtColor(binario1, cv.COLOR_GRAY2RGB)
print("chegou2")


for i in range(955):
    for j in range(1279):
        if(back[i,j,0] == 255 and back[i,j,1] == 255 and back[i,j,2] == 255):
            back[i,j] = img[i,j]
            
plt.imshow(back)
#plt.imshow(binario1, cmap = 'gray')

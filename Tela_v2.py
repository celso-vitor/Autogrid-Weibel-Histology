# -*- coding: utf-8 -*-
"""
Created on Thu Jan 27 19:24:23 2022

@author: sergi
"""

import numpy as np
import cv2 as cv
from tkinter import *
from PIL import Image, ImageTk
import skimage.morphology as mm
from skimage.segmentation import flood, flood_fill
import math as mt

from tkinter import ttk
from tkinter import filedialog


import numpy as np
import cv2 as cv
from tkinter import *
from PIL import Image, ImageTk
import skimage.morphology as mm
from skimage.segmentation import flood, flood_fill
import math as mt

from tkinter import ttk

import matplotlib.pyplot as plt

image_name = "imagens/aaa.jpg"
original = cv.imread(image_name)
original = cv.resize(original, (0,0), fx=0.5, fy=0.5)
canal_vermelho = original[:,:,0]
_,binario_vermelho = cv.threshold(canal_vermelho,127,255,cv.THRESH_BINARY)
canal_verde = original[:,:,2]
_,binario_verde = cv.threshold(canal_verde,127,255,cv.THRESH_BINARY)


class Paint():
    def __init__(self,root):
        self.root = root
        self.root.title = ("Grade Weibel")
        self.root.geometry("900x600")
        self.root.configure(background='white')
        self.root.resizable(0,0)
        #self.InputPath = folder_selected = filedialog.askdirectory()

        self.pen_color = 'black'
        
        # Opções de cores, branco = estroma, preto = epitelio, cinza = lumen
        self.color_frame = LabelFrame(self.root,  font = ('arial',12), bd = 5,relief=RIDGE, bg = 'white')
        self.color_frame.place(x = 0,y = 0,width = 40,height = 86)
        j = 0
        colors = ['black', 'white', 'gray']
        for color in colors:
            Button(self.color_frame, bg=color,bd = 2, relief=RIDGE, width = 3, command=lambda col = color:self.select_color(col)).grid(row = j,column = 1)
            j+=1
        
        #menu superior 
        self.menu_bar = Menu(self.root)
        self.file_menu = Menu(self.menu_bar)
        #self.file_menu.add_command(label="New")
        #self.file_menu.add_separator()
        self.menu_bar.add_cascade(label="Folder", menu=self.file_menu,command=self.select)
        self.menu_bar.bind("<Button-3>",self.select)
        self.menu_bar.add_cascade(label="Ajuda", menu=self.file_menu)
        self.root.config(menu=self.menu_bar)
        #self.folder_selected = filedialog.askdirectory()
        #print(self.folder_selected)
        
        #trocar imagem
        self.label = ttk.Label(text="Selecione o tipo da imagem")
        self.label.place(x = 0, y = 110)
        self.img_choice = ttk.Combobox(self.root, values = ["original","canal verde", "canal vermelho"])
        self.img_choice.place(x = 0,y = 130)
        self.img_choice.bind("<<ComboboxSelected>>",self.select_image)
        
        #botoes
        self.apply_button = Button(self.root, text= "Aplicar", bd = 4, bg = 'white',command=self.reset, width = 8, relief = RIDGE)
        self.apply_button.place(x=0, y = 300)
        self.apply_button.bind("<B1-Motion>",self.reset)
        
        self.grade_button = Button(self.root, text= "Grade", bd = 4, bg = 'white',command=self.img, width = 8, relief = RIDGE)
        self.grade_button.place(x=0, y = 327)    
        self.grade_button.bind("<B1-Motion>",self.img)
        
        self.save_button = Button(self.root, text= "Salvar", bd = 4, bg = 'white',command=self.img, width = 8, relief = RIDGE)
        self.save_button.place(x=0, y = 354)    
        #self.grade_button.bind("<B1-Motion>",self.img)       
        
        #tamanho do desenho        
        self.pen_size_frame = LabelFrame(self.root, text='Tam', bd = 5, bg = 'white', font=('arial',12),relief = RIDGE)
        self.pen_size_frame.place(x = 0, y = 385, height = 180, width = 70)        
        self.pen_size = Scale(self.pen_size_frame, orient=VERTICAL,from_ = 50, to = 0, length = 120)
        self.pen_size.set(5)
        self.pen_size.grid(row = 0, column = 1, padx = 15)
        
        #tamanho do disco        
        self.disk_size_frame = LabelFrame(self.root, text='Disco', bd = 5, bg = 'white', font=('arial',12),relief = RIDGE)
        self.disk_size_frame.place(x = 0, y = 160, height = 70, width = 380)        
        self.disk_size = Scale(self.disk_size_frame,orient=HORIZONTAL, from_ = 0, to = 20, length = 100)
        self.disk_size.set(6)
        self.disk_size.grid(row = 0, column = 1, padx = 15)    

        #valor do threshold        
        self.th_size_frame = LabelFrame(self.root, text='Threshold', bd = 5, bg = 'white', font=('arial',12),relief = RIDGE)
        self.th_size_frame.place(x = 0, y = 230, height = 70, width = 380)        
        self.th_size = Scale(self.th_size_frame,orient=HORIZONTAL, from_ = 0, to = 255, length = 100)
        self.th_size.set(127)
        self.th_size.grid(row = 0, column = 1, padx = 15) 
        
        #importa imagem
        self.img_original = cv.imread(image_name)
        self.img_original = cv.resize(self.img_original, (0,0), fx=0.5, fy=0.5)
        self.height, self.width, no_channels = self.img_original.shape
        
        #coloca imagem no canva                
        self.canvas = Canvas(self.root,  bd = 5, relief=GROOVE, height = self.height, width = self.width)
        self.canvas.pack()
        self.canvas.place(x = 160, y = 0)
        self.photo = ImageTk.PhotoImage(image = Image.fromarray(self.img_original))  
        
        self.canvas.create_image(0, 0, anchor=NW, image=self.photo) 
               
        self.canvas.bind("<B1-Motion>",self.paint)
        
        self.reset()
        
        #Printa resultados
    
    
    #selecionao folder
    def select(self, event):
        self.folder_selected = filedialog.askdirectory()
        print('ssss')

    
    #função de pintar na tela    
    def paint(self, event):
        x1,y1 = (event.x-2),(event.y-2)
        x2,y2 = (event.x+2),(event.y+2)
        global binario_verde
        global binario_vermelho
        if(self.img_choice.get() == "canal verde"):        
            if(self.pen_color == "white"):
                cv.line(binario_verde,(x1,y1),(x2,y2),255,thickness=self.pen_size.get())
                self.canvas.create_oval(x1,y1,x2,y2,fill=self.pen_color,outline=self.pen_color,width=self.pen_size.get())
            if(self.pen_color == "black"):
                cv.line(binario_verde,(x1,y1),(x2,y2),0,thickness=self.pen_size.get())
                #self.canvas.create_line(x1,y1,x2,y2,width=self.pen_size.get(),fill='black')
                
                self.canvas.create_oval(x1,y1,x2,y2,fill=self.pen_color,outline=self.pen_color,width=self.pen_size.get())
                #self.select_image(event)

            if(self.pen_color == "gray"):
                binario_verde = flood_fill(binario_verde, (event.y,event.x),127) 
                self.select_image(event)
        if(self.img_choice.get() == "canal vermelho"):        
            if(self.pen_color == "white"):
                cv.line(binario_vermelho,(x1,y1),(x2,y2),255,thickness=self.pen_size.get())
                self.canvas.create_oval(x1,y1,x2,y2,fill=self.pen_color,outline=self.pen_color,width=self.pen_size.get())
            if(self.pen_color == "black"):
                cv.line(binario_vermelho,(x1,y1),(x2,y2),0,thickness=self.pen_size.get())
                self.canvas.create_oval(x1,y1,x2,y2,fill=self.pen_color,outline=self.pen_color,width=self.pen_size.get())
            if(self.pen_color == "gray"):
                binario_vermelho = flood_fill(binario_vermelho, (event.y,event.x),127) 
                self.select_image(event)
                
                
        #width=self.pen_size.get()
    def select_color(self,col):
        self.pen_color = col
        
    def select_image(self, event):
        self.disk = self.disk_size.get()
        self.th = self.th_size.get()
        if(self.img_choice.get() == "original"):
            
            #importa imagem
            self.img_original = cv.imread(image_name)
            self.img_original = cv.resize(self.img_original, (0,0), fx=0.5, fy=0.5)
            self.height, self.width, no_channels = self.img_original.shape
            
            #coloca imagem no canva                
            self.canvas = Canvas(self.root,  bd = 5, relief=GROOVE, height = self.height, width = self.width)
            self.canvas.pack()
            self.canvas.place(x = 160, y = 0)
            self.photo = ImageTk.PhotoImage(image = Image.fromarray(self.img_original))  
            
            self.canvas.create_image(0, 0, anchor=NW, image=self.photo) 
                   
            self.canvas.bind("<B1-Motion>",self.paint)        
        if(self.img_choice.get() == "canal verde"):
            
            self.img_original = binario_verde
            #self.img_original = cv.resize(self.img_original, (0,0), fx=0.5, fy=0.5)
            #self.canal__verde = self.img_original[:,:,1]
            #_,self.binario1 = cv.threshold(self.canal__verde,self.th,255,cv.THRESH_BINARY)
            #self.img_original = self.binario1
            self.height, self.width = self.img_original.shape

        
            #coloca imagem no canva                
            self.canvas = Canvas(self.root,  bd = 5, relief=GROOVE, height = self.height, width = self.width)
            self.canvas.pack()
            self.canvas.place(x = 160, y = 0)
            self.photo = ImageTk.PhotoImage(image = Image.fromarray(self.img_original))          
            self.canvas.create_image(0, 0, anchor=NW, image=self.photo)                
            self.canvas.bind("<B1-Motion>",self.paint)
        if(self.img_choice.get() == "canal vermelho"):
            
            self.img_original = binario_vermelho
            #self.img_original = cv.resize(self.img_original, (0,0), fx=0.5, fy=0.5)
            #self.canal__vermelho = self.img_original[:,:,0]
           # _,self.binario1 = cv.threshold(self.canal__vermelho,self.th,255,cv.THRESH_BINARY)
            #self.img_original = self.binario1
            self.height, self.width = self.img_original.shape

            #coloca imagem no canva                
            self.canvas = Canvas(self.root,  bd = 5, relief=GROOVE, height = self.height, width = self.width)
            self.canvas.pack()
            self.canvas.place(x = 160, y = 0)
            self.photo = ImageTk.PhotoImage(image = Image.fromarray(self.img_original))          
            self.canvas.create_image(0, 0, anchor=NW, image=self.photo)                
            self.canvas.bind("<B1-Motion>",self.paint)        

    def reset(self):
        global binario_verde
        global binario_vermelho
        self.disk = self.disk_size.get()
        self.th = self.th_size.get()
        
        #reseta verde com novos valores
        self.img_original = cv.imread(image_name)
        self.img_original = cv.resize(self.img_original, (0,0), fx=0.5, fy=0.5)
        self.canal_verde = self.img_original[:,:,2]
        _,self.binario1 = cv.threshold(self.canal_verde,self.th,255,cv.THRESH_BINARY)
        self.img_original = self.binario1
        self.height, self.width = self.img_original.shape

        # tira pontos pequenos e fecha buracos pequenos          
        self.Bc = np.array([[0,1,0],[1,1,1],[0,1,0]])
        self.B = mm.disk(self.disk)
        self.ero = mm.dilation(self.img_original,selem=self.B)
        self.abe = np.int32(mm.reconstruction(self.ero,self.img_original, method='erosion', selem=self.Bc))
        
        self.Bc = np.array([[0,1,0],[1,1,1],[0,1,0]])
        self.B = mm.disk(self.disk)
        self.ero = mm.erosion(self.abe,selem=self.B)
        self.abe = np.int32(mm.reconstruction(self.ero,self.abe, method='dilation', selem=self.Bc))
        
        self.img_original = self.abe
        binario_verde = self.img_original
        
        #reseta vermelho com novos valores
        self.img_original = cv.imread(image_name)
        self.img_original = cv.resize(self.img_original, (0,0), fx=0.5, fy=0.5)
        self.canal_vermelho = self.img_original[:,:,0]
        _,self.binario1 = cv.threshold(self.canal_vermelho,self.th,255,cv.THRESH_BINARY)
        self.img_original = self.binario1
        self.height, self.width = self.img_original.shape

        # tira pontos pequenos e fecha buracos pequenos          
        self.Bc = np.array([[0,1,0],[1,1,1],[0,1,0]])
        self.B = mm.disk(self.disk)
        self.ero = mm.dilation(self.img_original,selem=self.B)
        self.abe = np.int32(mm.reconstruction(self.ero,self.img_original, method='erosion', selem=self.Bc))
        
        self.Bc = np.array([[0,1,0],[1,1,1],[0,1,0]])
        self.B = mm.disk(self.disk)
        self.ero = mm.erosion(self.abe,selem=self.B)
        self.abe = np.int32(mm.reconstruction(self.ero,self.abe, method='dilation', selem=self.Bc))
        
        self.img_original = self.abe
        binario_vermelho = self.img_original      
        self.select_image(1)

    
    def img(self):
        global binario_vermelho
        global binario_verde

        global original
        self.epitelio = 0
        self.estroma = 0
        self.lumen = 0
        if(self.img_choice.get() == "original"):            

            self.grade_original = original
            #elf.height, self.width, self.a = self.grade_original.shape
            
            #for i in range(100,500,40):
            #    for j in range(100,700,40):
            #        self.grade_original[i:i+5,j:j+5] = [0,0,0]
            #coloca imagem no canva
            self.canvas = Canvas(self.root,  bd = 5, relief=GROOVE, height = self.height, width = self.width)
            self.canvas.pack()
            self.canvas.place(x = 160, y = 0)
            self.photo = ImageTk.PhotoImage(image = Image.fromarray(self.grade_original))          
            self.canvas.create_image(0, 0, anchor=NW, image=self.photo)  
            
        if(self.img_choice.get() == "canal verde"):
            
            self.grade_verde = cv.cvtColor(np.uint8(binario_verde), cv.COLOR_GRAY2RGB)
            self.height, self.width, self.a = self.grade_verde.shape
            #img = cv.imread(imagem)
            self.linha = 5
            self.coluna = 8
            self.preto = (0,0,0)
            self.vermelho = (255,0,0)
            self.azul = (0,0,255)
            self.branco = (255,255,255)
            
            self.z = int(self.grade_verde.shape[0]//12.12)
            
            self.h = int(12.12*self.z) # altura da grade
            self.l = int(12*self.z)    # largura da grade
            
            self.b = int((3/4)*self.z)
            
            self.qt = int(11*self.z)
            
            self.x = int((self.z/2)*mt.sqrt(3))
            
            self.y = int((self.h - 13*self.x)/2)
            
            self.a = int(0)
            self.n = self.b + self.qt
            while self.n != self.l:
                self.n = self.b + self.qt + int(self.z/4) + self.a
                self.retorno = int(self.z/4) + self.a
                self.a = self.a + 1
                
            for j in range(0,14,2):
                for i in range(0,6): 
                    self.grade_verde[self.linha + self.x*j + self.y, self.coluna + 1 + self.b + 2*i*self.z:self.coluna + self.b + (2*i+1)*self.z - 1] = self.azul # Só enfeite
                    self.grade_verde[self.linha + self.x*j + self.y, self.coluna + self.b + 2*i*self.z] = self.vermelho
                    self.grade_verde[self.linha + self.x*j + self.y, self.coluna + self.b + (2*i+1)*self.z] =self. vermelho
                    ## 1
                    aux_i = binario_verde[self.linha + self.x*j + self.y, self.coluna + self.b + 2*i*self.z]
                    cont1 = np.count_nonzero(np.logical_and(aux_i>=0, aux_i<=5))        
                    cont2 = np.count_nonzero(np.logical_and(aux_i>=120, aux_i<=140))
                    cont3 = np.count_nonzero(np.logical_and(aux_i>=250, aux_i<=256))
                    
                    if max(cont1, cont2, cont3) == cont1:            
                        self.epitelio +=1
                    elif max(cont1, cont2, cont3) == cont2:
                        self.lumen +=1
                    elif max(cont1, cont2, cont3) == cont3:
                        self.estroma +=1        
                        
                    ## 2
                    aux_i = binario_verde[self.linha + self.x*j + self.y, self.coluna + self.b + (2*i+1)*self.z]
                    cont1 = np.count_nonzero(np.logical_and(aux_i>=0, aux_i<=5))        
                    cont2 = np.count_nonzero(np.logical_and(aux_i>=120, aux_i<=140))
                    cont3 = np.count_nonzero(np.logical_and(aux_i>=250, aux_i<=256))
                    
                    if max(cont1, cont2, cont3) == cont1:            
                        self.epitelio +=1
                    elif max(cont1, cont2, cont3) == cont2:
                        self.lumen +=1
                    elif max(cont1, cont2, cont3) == cont3:
                        self.estroma +=1   


                    
            for j in range(1,14,2):
                for i in range(0,6):
                    self.grade_verde[self.linha + self.x*j + self.y, self.coluna + 1 + self.retorno + 2*i*self.z:self.coluna + self.retorno + (2*i+1)*self.z - 1] = self.azul # Só enfeite
                    self.grade_verde[self.linha + self.x*j + self.y, self.coluna + self.retorno + 2*i*self.z] = self.vermelho
                    self.grade_verde[self.linha + self.x*j + self.y, self.coluna +self.retorno + (2*i+1)*self.z] = self.vermelho
                    
                    
                    ## 1
                    aux_i = binario_verde[self.linha + self.x*j + self.y, self.coluna + self.retorno + 2*i*self.z]
                    cont1 = np.count_nonzero(np.logical_and(aux_i>=0, aux_i<=5))        
                    cont2 = np.count_nonzero(np.logical_and(aux_i>=120, aux_i<=140))
                    cont3 = np.count_nonzero(np.logical_and(aux_i>=250, aux_i<=256))
                    
                    if max(cont1, cont2, cont3) == cont1:            
                        self.epitelio +=1
                    elif max(cont1, cont2, cont3) == cont2:
                        self.lumen +=1
                    elif max(cont1, cont2, cont3) == cont3:
                        self.estroma +=1        
                        
                    ## 2
                    aux_i = binario_verde[self.linha + self.x*j + self.y, self.coluna +self.retorno + (2*i+1)*self.z]
                    cont1 = np.count_nonzero(np.logical_and(aux_i>=0, aux_i<=5))        
                    cont2 = np.count_nonzero(np.logical_and(aux_i>=120, aux_i<=140))
                    cont3 = np.count_nonzero(np.logical_and(aux_i>=250, aux_i<=256))
                    
                    if max(cont1, cont2, cont3) == cont1:            
                        self.epitelio +=1
                    elif max(cont1, cont2, cont3) == cont2:
                        self.lumen +=1
                    elif max(cont1, cont2, cont3) == cont3:
                        self.estroma +=1   


                         
            # Linhas horizontais.
            
            self.grade_verde[self.linha    ,self.coluna:self.coluna + self.l] = self.preto
            self.grade_verde[self.linha +  self.h,self.coluna:self.coluna + self.l] = self.preto
            
            # Linhas verticais.
            
            self.grade_verde[self.linha:self.linha +self.h, self.coluna] = self.preto
            self.grade_verde[self.linha:self.linha +self.h, self.coluna + self.l] = self.preto

            print("Epitelio: ",self.epitelio, "Estroma: ",self.estroma, "Lumen :", self.lumen)             
            
                      
            #coloca imagem no canva
            self.canvas = Canvas(self.root,  bd = 5, relief=GROOVE, height = self.height, width = self.width)
            self.canvas.pack()
            self.canvas.place(x = 160, y = 0)
            self.photo = ImageTk.PhotoImage(image = Image.fromarray(self.grade_verde))          
            self.canvas.create_image(0, 0, anchor=NW, image=self.photo)              
        if(self.img_choice.get() == "canal vermelho"):
            
            #print(binario_verde.depth())
            self.grade_vermelho = cv.cvtColor(np.uint8(binario_vermelho), cv.COLOR_GRAY2RGB)
            self.height, self.width, self.a = self.grade_vermelho.shape
            
            #img = cv.imread(imagem)
            self.linha = 8
            self.coluna = 110
            self.preto = (0,0,0)
            self.vermelho = (255,0,0)
            self.azul = (0,0,255)
            self.branco = (255,255,255)
            
            self.z = int(self.grade_vermelho.shape[0]//12.12)
            
            self.h = int(12.12*self.z) # altura da grade
            self.l = int(12*self.z)    # largura da grade
            
            self.b = int((3/4)*self.z)
            
            self.qt = int(11*self.z)
            
            self.x = int((self.z/2)*mt.sqrt(3))
            
            self.y = int((self.h - 13*self.x)/2)
            
            self.a = int(0)
            self.n = self.b + self.qt
            while self.n != self.l:
                self.n = self.b + self.qt + int(self.z/4) + self.a
                self.retorno = int(self.z/4) + self.a
                self.a = self.a + 1
                
            for j in range(0,14,2):
                for i in range(0,6): 
                    self.grade_vermelho[self.linha + self.x*j + self.y, self.coluna + 1 + self.b + 2*i*self.z:self.coluna + self.b + (2*i+1)*self.z - 1] = self.azul # Só enfeite
                    self.grade_vermelho[self.linha + self.x*j + self.y, self.coluna + self.b + 2*i*self.z] = self.vermelho
                    self.grade_vermelho[self.linha + self.x*j + self.y, self.coluna + self.b + (2*i+1)*self.z] =self. vermelho
                    ## 1
                    aux_i = binario_vermelho[self.linha + self.x*j + self.y, self.coluna + self.b + 2*i*self.z]
                    cont1 = np.count_nonzero(np.logical_and(aux_i>=0, aux_i<=5))        
                    cont2 = np.count_nonzero(np.logical_and(aux_i>=120, aux_i<=140))
                    cont3 = np.count_nonzero(np.logical_and(aux_i>=250, aux_i<=256))
                    
                    if max(cont1, cont2, cont3) == cont1:            
                        self.epitelio +=1
                    elif max(cont1, cont2, cont3) == cont2:
                        self.lumen +=1
                    elif max(cont1, cont2, cont3) == cont3:
                        self.estroma +=1        
                        
                    ## 2
                    aux_i = binario_vermelho[self.linha + self.x*j + self.y, self.coluna + self.b + (2*i+1)*self.z]
                    cont1 = np.count_nonzero(np.logical_and(aux_i>=0, aux_i<=5))        
                    cont2 = np.count_nonzero(np.logical_and(aux_i>=120, aux_i<=140))
                    cont3 = np.count_nonzero(np.logical_and(aux_i>=250, aux_i<=256))
                    
                    if max(cont1, cont2, cont3) == cont1:            
                        self.epitelio +=1
                    elif max(cont1, cont2, cont3) == cont2:
                        self.lumen +=1
                    elif max(cont1, cont2, cont3) == cont3:
                        self.estroma +=1   


                    
            for j in range(1,14,2):
                for i in range(0,6):
                    self.grade_vermelho[self.linha + self.x*j + self.y, self.coluna + 1 + self.retorno + 2*i*self.z:self.coluna + self.retorno + (2*i+1)*self.z - 1] = self.azul # Só enfeite
                    self.grade_vermelho[self.linha + self.x*j + self.y, self.coluna + self.retorno + 2*i*self.z] = self.vermelho
                    self.grade_vermelho[self.linha + self.x*j + self.y, self.coluna +self.retorno + (2*i+1)*self.z] = self.vermelho
                    
                    
                    ## 1
                    aux_i = binario_vermelho[self.linha + self.x*j + self.y, self.coluna + self.retorno + 2*i*self.z]
                    cont1 = np.count_nonzero(np.logical_and(aux_i>=0, aux_i<=5))        
                    cont2 = np.count_nonzero(np.logical_and(aux_i>=120, aux_i<=140))
                    cont3 = np.count_nonzero(np.logical_and(aux_i>=250, aux_i<=256))
                    
                    if max(cont1, cont2, cont3) == cont1:            
                        self.epitelio +=1
                    elif max(cont1, cont2, cont3) == cont2:
                        self.lumen +=1
                    elif max(cont1, cont2, cont3) == cont3:
                        self.estroma +=1        
                        
                    ## 2
                    aux_i = binario_vermelho[self.linha + self.x*j + self.y, self.coluna +self.retorno + (2*i+1)*self.z]
                    cont1 = np.count_nonzero(np.logical_and(aux_i>=0, aux_i<=5))        
                    cont2 = np.count_nonzero(np.logical_and(aux_i>=120, aux_i<=140))
                    cont3 = np.count_nonzero(np.logical_and(aux_i>=250, aux_i<=256))
                    
                    if max(cont1, cont2, cont3) == cont1:            
                        self.epitelio +=1
                    elif max(cont1, cont2, cont3) == cont2:
                        self.lumen +=1
                    elif max(cont1, cont2, cont3) == cont3:
                        self.estroma +=1   


                         
            # Linhas horizontais.
            
            self.grade_vermelho[self.linha    ,self.coluna:self.coluna + self.l] = self.preto
            self.grade_vermelho[self.linha +  self.h,self.coluna:self.coluna + self.l] = self.preto
            
            # Linhas verticais.
            
            self.grade_vermelho[self.linha:self.linha +self.h, self.coluna] = self.preto
            self.grade_vermelho[self.linha:self.linha +self.h, self.coluna + self.l] = self.preto

            print("Epitelio: ",self.epitelio, "Estroma: ",self.estroma, "Lumen :", self.lumen)            
            #coloca imagem no canva
            self.canvas = Canvas(self.root,  bd = 5, relief=GROOVE, height = self.height, width = self.width)
            self.canvas.pack()
            self.canvas.place(x = 160, y = 0)
            self.photo = ImageTk.PhotoImage(image = Image.fromarray(self.grade_vermelho))          
            self.canvas.create_image(0, 0, anchor=NW, image=self.photo)               

       
        
if __name__ == '__main__':
    root = Tk()
    p = Paint(root)
    root.mainloop()
    plt.imshow(binario_verde)

"""
def separa_canais(img):
    c_azul = img[:,:,2]
    c_verde = img[:,:,1]
    c_vermelho = img[:,:,0]
    return c_azul, c_verde, c_vermelho    
"""
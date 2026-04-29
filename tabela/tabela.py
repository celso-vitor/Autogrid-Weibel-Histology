import xlsxwriter
      
workbook = xlsxwriter.Workbook('Resultados da Grade.xlsx')
worksheet = workbook.add_worksheet()

linha = 5
coluna = 3

################################################# CABEÇALHO

formato_titulo = workbook.add_format({
                                        'bold':     True,
                                        'align':    'center',
                                        'valign':   'vcenter',
                                    })

titulos = ['EPITELIO', 'LUMEN', 'ESTROMA', 'EPITELIO (%)', 'LUMEN (%)', 'ESTROMA (%)', 'POSIÇÃO DA GRADE']

for i in range(len(titulos)):
    worksheet.write(linha,coluna + i,titulos[i], formato_titulo)
    
################################################# SEQUÊNCIA DE ANIMAIS

formato_animal = workbook.add_format({
                                        'bold':     True,
                                        'align':    'center',
                                        'valign':   'vcenter',
                                        'fg_color': '#FFFF00'
                                    })

nome_animal = ['R1']

for i in range(len(nome_animal)):
    worksheet.write(linha,coluna-1,nome_animal[i], formato_animal)
    
################################################# SÃO OS RESULTADOS QUE IRÃO COMPOR A TABELA
    
formato_celulas = workbook.add_format({
                                        'align':    'center',
                                        'valign':   'vcenter',
                                    })

valores = [[0,0,0],[1,1,1],[2,2,2],[3,3,3],[4,4,4],[5,5,5],[6,6,6],[7,7,7],[8,8,8],[9,9,9]]

subvalores = []

linha1 = linha + 1

soma_eptelio, soma_lumen, soma_estroma = 0, 0, 0

for i in range(len(valores)):
    worksheet.write(linha1 + i,coluna+0,valores[i][0], formato_celulas)
    worksheet.write(linha1 + i,coluna+1,valores[i][1], formato_celulas)
    worksheet.write(linha1 + i,coluna+2,valores[i][2], formato_celulas)
    
    worksheet.write(linha1 + i,coluna+3,(valores[i][0]*100)/168, formato_celulas)
    worksheet.write(linha1 + i,coluna+4,(valores[i][1]*100)/168, formato_celulas)
    worksheet.write(linha1 + i,coluna+5,(valores[i][2]*100)/168, formato_celulas)
    
    soma_eptelio = soma_eptelio + valores[i][0]
    soma_lumen = soma_lumen + valores[i][1]
    soma_estroma = soma_estroma + valores[i][2]
    
    
worksheet.merge_range(6,9,15,9,posicao(2), formato_celulas)  

worksheet.write(linha1+len(valores),5,'MÉDIAS', formato_animal)

worksheet.write(linha1+len(valores),6,soma_eptelio, formato_celulas)
worksheet.write(linha1+len(valores),7,soma_lumen, formato_celulas)
worksheet.write(linha1+len(valores),8,soma_estroma, formato_celulas)

workbook.close()

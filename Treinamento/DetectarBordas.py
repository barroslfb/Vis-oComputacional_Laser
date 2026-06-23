import numpy as np
import cv2 as cv

# Fontes:
# https://docs.opencv.org/4.13.0/da/d22/tutorial_py_canny.html
# https://www.youtube.com/watch?v=PS7zHKwXWRM&t=194s&pp=0gcJCTkLAYcqIYzv


# Função para a janela de comando
def callback(valor):
    pass



# CÓDIGO ADAPTADO DA ATIVIDADE "AbrirCamera.py"
# Selecionando a câmera
cap = cv.VideoCapture(0)

# Caso ocorra um problema na câmera
if cap.isOpened() != True:
    print("Não foi possível abrir a câmera.")

# CRIAÇÃO DE JANELA DE COMANDO
winName = 'canny'
cv.namedWindow(winName)
cv.createTrackbar('min', winName, 0, 255, callback)
cv.createTrackbar('max', winName, 0, 255, callback)

# Loop que vai ler a câmera
while True:

    # Realizando a leitura da câmera
    ret, frame = cap.read() # cap.read() retorna uma tupla, o valor 0 vai para ret (verificar se está realizando a leitura)
                            # e o valor 1 vai para frame, uma matriz de captura

    # Caso ocorra uma falha durante a leitura
    if ret != True:
        print("Não é possível receber o frame.")
        break

    # ALTERAÇÕES PARA REALIZAR A LEITURA DAS BORDAS
    frame = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)

    min = cv.getTrackbarPos('min', winName)
    max = cv.getTrackbarPos('max', winName)
    imagemTratada = cv.Canny(frame, min, max)

    # Mostrando a câmera
    cv.imshow('imagemTratada', imagemTratada)
    if cv.waitKey(1) == ord('q'):
        break

# Liberando a câmera
cap.release()
cv.destroyAllWindows()
import numpy as np
import cv2 as cv

# Fontes: 
# https://docs.opencv.org/4.x/dd/d43/tutorial_py_video_display.html
# https://www.youtube.com/watch?v=rKcwcARdg9M

# Selecionando a câmera
cap = cv.VideoCapture(0)

# Caso ocorra um problema na câmera
if cap.isOpened() != True:
    print("Não foi possível abrir a câmera.")


# Loop que vai ler a câmera
while True:

    # Realizando a leitura da câmera
    ret, frame = cap.read() # cap.read() retorna uma tupla, o valor 0 vai para ret (verificar se está realizando a leitura)
                            # e o valor 1 vai para frame, uma matriz de captura

    # Caso ocorra uma falha durante a leitura
    if ret != True:
        print("Não é possível receber o frame.")
        break

    # Mostrando a câmera
    cv.imshow('frame', frame)
    if cv.waitKey(1) == ord('q'):
        break

# Liberando a câmera
cap.release()
cv.destroyAllWindows()
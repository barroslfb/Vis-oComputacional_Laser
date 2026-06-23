import numpy as np
import cv2 as cv


# Função para a janela de comando
def callback(valor):
    pass



# Selecionando a câmera
cap = cv.VideoCapture(0)

# Caso ocorra um problema na câmera
if cap.isOpened() != True:
    print("Não foi possível abrir a câmera.")



# Variáveis
maior_score = 0
score_antigo = 0
parado = 0
i = 0
primeira_iteracao = True

# Loop que vai ler a câmera
while True:

    # Realizando a leitura da câmera
    ret, frame = cap.read() # cap.read() retorna uma tupla, o valor 0 vai para ret (verificar se está realizando a leitura)
                            # e o valor 1 vai para frame, uma matriz de captura

    # Caso ocorra uma falha durante a leitura
    if ret != True:
        print("Não é possível receber o frame.")
        break

    # Transformando a imagem para cinza
    imagem_cinza = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
    if primeira_iteracao:
        imagem_cinza_antiga = imagem_cinza
        primeira_iteracao = False

    # Mostrando a câmera
    cv.imshow('frame', frame)

    # Verificando se o drone está parado
    if np.mean(cv.absdiff(imagem_cinza, imagem_cinza_antiga)) < 5 and parado == 0:
        parado = 1
        maior_score = 0
        score_antigo = 0
    elif np.mean(cv.absdiff(imagem_cinza, imagem_cinza_antiga)) >= 5 and parado == 1:
        parado = 0
        cv.imwrite(f'melhor_imagem{i}.jpg', melhor_frame)
        i += 1

    # Após o drone voltar a movimento, ele salva a imagem menos borrada
    if parado == 1:

        # Criando a matriz pós operador laplaciano
        laplacian = cv.Laplacian(frame, cv.CV_64F)

        # Valor da variância
        score = np.var(laplacian)
        print(score)

        if score > maior_score:
            maior_score = score
            melhor_frame = frame

       
    imagem_cinza_antiga = imagem_cinza

    # Encerrando o loop
    if cv.waitKey(1) == ord('q'):
        break




# Liberando a câmera
cap.release()
cv.destroyAllWindows()
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

def derivadas():
    a = np.sum((X_r - np.mean(X_r))*(Y_r - np.mean(Y_r)))/np.sum((X_r - np.mean(X_r))**2)
    b = np.mean(Y_r) - a*np.mean(X_r)
    return a,b

def calcula_erro(a,b):
    erro = 0
    for x_r, y_r in zip(X_r, Y_r):
        y_p = a * x_r + b
        erro += (y_r - y_p) ** 2
    return erro

data = pd.read_excel('data.xlsx')
X_r = data['x']
Y_r = data['y']

N = 100
A = np.linspace(-10,10,N)
B = np.linspace(-10,10,N)

erros = np.zeros(shape = (N,N))

menor_erro = calcula_erro(A[0],B[0])
melhor_a = A[0]
melhor_b = B[0]

for i,a in enumerate(A):
    for j,b in enumerate(B):
        erro = calcula_erro(a,b)
        erros[i][j] = erro
        if erro < menor_erro:
            menor_erro = erro
            melhor_a = a
            melhor_b = b



a,b = derivadas()
reta = a*X_r + b
melhor_reta = melhor_a * X_r + melhor_b
plt.plot(X_r,melhor_reta,'r',label = f'Melhor a: {melhor_a:.2f}\nMelhor b: {melhor_b:.2f}')
plt.plot(X_r,Y_r,'bo',label = 'Dados')
plt.plot(X_r,reta,'g',label = f'Derivadas: \na = {a}\nb = {b}')
plt.legend()
plt.figure()
fig, ax = plt.subplots(subplot_kw={"projection": "3d"})
X, Y = np.meshgrid(A, B)
ax.plot_surface(X, Y, erros, cmap='viridis')
plt.show()

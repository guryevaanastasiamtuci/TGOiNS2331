
import numpy as np

# Функция активации: сигмоид
def sigmoid(x):
    return 1 / (1 + np.exp(-x))

# Производная функции активации: сигмоид
def sigmoid_derivative(x):
    return x * (1 - x)

# Параметры сети
input_size = 2  # Входной слой: 2 нейрона
hidden_size = 4  # Скрытый слой: 4 нейрона
output_size = 2  # Выходной слой: 2 нейрона
learning_rate = 0.35  # Скорость обучения

#  Входные данные
X = np.array([[0.1, -0.1]])  # Входной вектор размерностью (1x2)

#  Целевой выход 
Y = np.array([[0.5, 0.5]])

#  Матрицы весов 
# Инициализация случайных весов из интервала [-0.3, 0.3]
W1 = np.random.uniform(-0.3, 0.3, (input_size, hidden_size))
W2 = np.random.uniform(-0.3, 0.3, (hidden_size, output_size))

#  Обучение 
for epoch in range(10_000):
    #  Прямое распространение
    
    # Вход скрытого слоя: X * W1 => (1x2) * (2x4) = (1x4)
    hidden_input = np.dot(X, W1)
    
    # Выход скрытого слоя: применяем сигмоид
    hidden_output = sigmoid(hidden_input)
    
    # Вход выходного слоя: hidden_output * W2 => (1x4) * (4x2) = (1x2)
    output_input = np.dot(hidden_output, W2)
    
    # Выход выходного слоя: применяем сигмоид
    output_output = sigmoid(output_input)
    
    # Ошибка     error = Y - output_output
    
    if epoch % 1000 == 0:
        print(f"Эпоха {epoch}, Ошибка: {np.mean(np.abs(error))}")
    
    #  Обратное распространение
    
    # Градиент на выходном слое
    d_output = error * sigmoid_derivative(output_output)
    
    # Градиент на скрытом слое
    d_hidden = np.dot(d_output, W2.T) * sigmoid_derivative(hidden_output)
    
    #  Обновление весов     
    # Обновляем веса между скрытым и выходным слоем
    W2 += learning_rate * np.dot(hidden_output.T, d_output)
    
    # Обновляем веса между входным и скрытым слоем
    W1 += learning_rate * np.dot(X.T, d_hidden)

#  Итоговые результаты 
print("\nФинальные весовые матрицы:")
print("W1 (вход -> скрытый):")
print(W1)
print("W2 (скрытый -> выход):")
print(W2)

print("\nПредсказанный выход после обучения:")
print(output_output)
print("Целевое значение Y:", Y)
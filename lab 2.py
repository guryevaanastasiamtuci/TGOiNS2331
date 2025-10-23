import random

class LearningAgent:
    def __init__(self):
        self.actions = ["идти", "не идти"]
        self.weights = {action: 1.0 for action in self.actions}
        self.success_count = 0
        self.total_attempts = 0

    def choose_action(self):
        """Выбор действия на основе весов"""
        total_weight = sum(self.weights.values())
        probabilities = {
            action: weight / total_weight for action, weight in self.weights.items()
        }

        rand = random.uniform(0, 1)
        cumulative = 0
        for action, prob in probabilities.items():
            if rand < cumulative + prob:
                return action
            cumulative += prob

    def give_feedback(self, action, success):
        """Обновление весов в зависимости от результата"""
        reward = 1 if success else -1
        self.weights[action] += reward
        self.total_attempts += 1
        if success:
            self.success_count += 1

    def get_success_rate(self):
        """Возвращает процент успешных действий"""
        return (self.success_count / self.total_attempts) * 100 if self.total_attempts > 0 else 0


# === Запуск обучения ===
agent = LearningAgent()

print("🤖 Начало обучения...\n")

for step in range(20):
    print(f"🔁 Шаг {step + 1}")
    chosen_action = agent.choose_action()
    print(f"Агент выбрал действие: '{chosen_action}'")

    # Симуляция среды: если агент "идёт", есть шанс на успех
    if chosen_action == "идти":
        success = random.choice([True, False])  # 50% шанс успеха
        if success:
            print("✅ Действие 'идти' принесло результат!")
            agent.give_feedback(chosen_action, success=True)
        else:
            print("❌ Действие 'идти' не дало результата.")
            agent.give_feedback(chosen_action, success=False)
    else:
        print("🚫 Агент проигнорировал сигнал.")
        agent.give_feedback(chosen_action, success=False)

    print(f"⚖️ Текущие веса: {agent.weights}\n")

# === Итоги ===
print("🎓 Обучение завершено.")
print(f"Финальные веса действий: {agent.weights}")
print(f"Процент успешных действий: {agent.get_success_rate():.2f}%")
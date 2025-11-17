 'EOF'
import random

def get_temperature():
    """Возвращает случайную температуру от -20 до 35 градусов"""
    return random.randint(-20, 35)

def get_wind_speed():
    """Возвращает случайную скорость ветра от 0 до 25 м/с"""
    return random.randint(0, 25)

def display_weather():
    """Выводит информацию о температуре и скорости ветра"""
    temperature = get_temperature()
    wind_speed = get_wind_speed()
    
    print("=== Прогноз погоды ===")
    print(f"Температура: {temperature}°C")
    print(f"Скорость ветра: {wind_speed} м/с")
    
    # Дополнительная информация о погоде
    if temperature < 0:
        print("Одевайтесь теплее! На улице мороз.")
    elif temperature > 25:
        print("Жаркая погода! Не забудьте про воду.")
    
    if wind_speed > 15:
        print("Внимание! Сильный ветер.")
    elif wind_speed < 5:
        print("Ветер слабый, хорошая погода для прогулки.")

if __name__ == "__main__":
    display_weather()
EOF
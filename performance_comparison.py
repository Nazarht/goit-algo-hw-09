import time
import random
from greedy_coins import find_coins_greedy, find_min_coins, find_min_coins_memo


def validate_result(result, expected_amount):
    """
    Валідує результат: перевіряє, чи сума всіх монет дорівнює очікуваній сумі.
    
    Args:
        result: Словник із номіналами монет та їх кількістю
        expected_amount: Очікувана сума
        
    Returns:
        bool: True якщо валідація пройшла успішно, False інакше
    """
    total = sum(coin * count for coin, count in result.items())
    return total == expected_amount


def measure_time(func, amounts_list):
    """
    Вимірює середній час виконання функції на послідовності сум та валідує результати.
    
    Args:
        func: Функція для вимірювання
        amounts_list: Список сум для обчислення
        
    Returns:
        tuple: (середній час виконання в секундах, чи валідний результат)
    """
    start_time = time.perf_counter()
    all_valid = True
    for amount in amounts_list:
        result = func(amount)
        if not validate_result(result, amount):
            all_valid = False
    end_time = time.perf_counter()
    avg_time = (end_time - start_time) / len(amounts_list)
    return avg_time, all_valid

def measure_time_memo(func, amounts_list, min_coins_array = [], coin_used = []):
    """
    Вимірює середній час виконання функції з мемоїзацією на послідовності сум та валідує результати.
    
    Args:
        func: Функція для вимірювання
        amounts_list: Список сум для обчислення
        min_coins_array: Масив для мемоїзації
        coin_used: Масив для відстеження використаних монет
        
    Returns:
        tuple: (середній час виконання в секундах, масив мемоїзації, масив використаних монет, чи валідний результат)
    """
    start_time = time.perf_counter()
    all_valid = True
    for amount in amounts_list:
        result, min_coins_array, coin_used = func(amount, min_coins_array, coin_used)
        if not validate_result(result, amount):
            all_valid = False
    end_time = time.perf_counter()
    avg_time = (end_time - start_time) / len(amounts_list)
    return avg_time, min_coins_array, coin_used, all_valid


def compare_performance():
    """Порівнює продуктивність обох алгоритмів на послідовностях випадкових сум."""
    
    # Налаштування тестів: (мінімальна_сума, максимальна_сума, кількість_тестів)
    test_configs = [
        (1,      100,     100000), 
        (100,    500,     100000), 
        (500,    1000,    10000 ), 
        (1000,   5000,    10000 ), 
        (5000,   10000,   1000  ), 
        (10000,  50000,   1000  ), 
        (50000,  100000,  100   ),
        (100000, 1000000, 100   )
    ]
    
    print_width = 90
    print("=" * print_width)
    print("ПОРІВНЯННЯ ПРОДУКТИВНОСТІ АЛГОРИТМІВ")
    print("=" * print_width)
    print("Використовується послідовність випадкових чисел для чесного порівняння")
    print()
    print(f"{'Діапазон':<15} {'Жадібний (мкс)':<15} {'✓':<3} {'ДП (мкс)':<20} {'✓':<3} {'ДП + кеш (мкс)':<20} {'✓':<3} {'Тестів':<10}")
    print("-" * print_width)
    
    min_coins_array = []
    coin_used = []
    
    for min_amount, max_amount, num_tests in test_configs:
        # Генеруємо однакову послідовність випадкових чисел для всіх функцій
        random.seed(42)  # Фіксуємо seed для відтворюваності
        amounts_list = [random.randint(min_amount, max_amount) for _ in range(num_tests)]
        
        # Вимірюємо час для жадібного алгоритму
        greedy_time, greedy_valid = measure_time(find_coins_greedy, amounts_list)
        greedy_time = greedy_time * 1_000_000  # мікросекунди
        
        # Вимірюємо час для ДП (з новою послідовністю)
        dp_time, dp_valid = measure_time(find_min_coins, amounts_list)
        dp_time = dp_time * 1_000_000  # мікросекунди
        
        # Вимірюємо час для ДП з мемоїзацією (використовуємо ту саму послідовність)
        dp_time_memo, min_coins_array, coin_used, memo_valid = measure_time_memo(
            find_min_coins_memo, amounts_list, min_coins_array, coin_used
        )
        dp_time_memo = dp_time_memo * 1_000_000  # мікросекунди
        
        greedy_check = "✓" if greedy_valid else "✗"
        dp_check = "✓" if dp_valid else "✗"
        memo_check = "✓" if memo_valid else "✗"
        
        range_str = f"{min_amount}-{max_amount}"
        print(f"{range_str:<15} {greedy_time:<15.2f} {greedy_check:<3} {dp_time:<20.2f} {dp_check:<3} {dp_time_memo:<20.2f} {memo_check:<3} {num_tests:<10}")
    
    print()
    print("=" * print_width)
    print("АНАЛІЗ РЕЗУЛЬТАТІВ")
    print("=" * print_width)
    print()
    
    # Детальний аналіз для великої суми
    large_amount = 1234567
    print(f"Детальний аналіз для суми {large_amount}:")
    print()
    
    greedy_result = find_coins_greedy(large_amount)
    dp_result = find_min_coins(large_amount)
    
    # Для мемоїзації - починаємо з порожніх масивів
    min_coins_array = []
    coin_used = []
    dp_memo_result, min_coins_array, coin_used = find_min_coins_memo(large_amount, min_coins_array, coin_used)
    
    greedy_count = sum(greedy_result.values())
    dp_count = sum(dp_result.values())
    dp_memo_count = sum(dp_memo_result.values())
    
    greedy_valid = validate_result(greedy_result, large_amount)
    dp_valid = validate_result(dp_result, large_amount)
    memo_valid = validate_result(dp_memo_result, large_amount)
    
    print(f"Жадібний алгоритм:")
    print(f"  Кількість монет: {greedy_count}")
    print(f"  Комбінація: {greedy_result}")
    print(f"  Валідність: {'✓ Валідація пройдена' if greedy_valid else '✗ Помилка валідації'}")
    print()
    
    print(f"Динамічне програмування:")
    print(f"  Кількість монет: {dp_count}")
    print(f"  Комбінація: {dp_result}")
    print(f"  Валідність: {'✓ Валідація пройдена' if dp_valid else '✗ Помилка валідації'}")
    print()
    
    print(f"Динамічне програмування з мемоїзацією:")
    print(f"  Кількість монет: {dp_memo_count}")
    print(f"  Комбінація: {dp_memo_result}")
    print(f"  Валідність: {'✓ Валідація пройдена' if memo_valid else '✗ Помилка валідації'}")
    print(f"  Розмір кешу мемоїзації: {len(min_coins_array)} елементів")
    print()
    
    if greedy_count == dp_count == dp_memo_count:
        print("  Для даного набору монет [50, 25, 10, 5, 2, 1] всі алгоритми дають однаковий результат")
    else:
        print(f"⚠ Різниця в кількості монет: жадібний={greedy_count}, ДП={dp_count}, ДП з мемоїзацією={dp_memo_count}")


if __name__ == "__main__":
    compare_performance()


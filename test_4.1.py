import timeit
import random
import sys

sys.setrecursionlimit(10000)

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    
    result.extend(left[i:])
    result.extend(right[j:])
    return result

def timsort(arr):
    return sorted(arr)

def measure_time(sort_func, data):
    data_copy = data.copy()
    start_time = timeit.default_timer()
    result = sort_func(data_copy)
    end_time = timeit.default_timer() - start_time
    if result != sorted(data.copy()):
        print("ПОМИЛКА: Алгоритм некоректно відсортував масив!")
    
    return end_time

def main():
    print("ПОРІВНЯННЯ АЛГОРИТМІВ СОРТУВАННЯ")
    print("=" * 50)
    
    algorithms = {
        "Insertion Sort": insertion_sort,
        "Merge Sort": merge_sort,
        "Timsort (sorted)": timsort
    }
    
    sizes = [100, 500, 1000, 5000]
    results = {}
    
    for size in sizes:
        print(f"\n{'='*50}")
        print(f"Тестування на масиві з {size} елементів")
        print('='*50)
        
        random.seed(42)
        test_data = [random.randint(0, 10000) for _ in range(size)]
        
        for name, func in algorithms.items():
            times = []
            for _ in range(3):
                time_taken = measure_time(func, test_data)
                times.append(time_taken)
            
            avg_time = sum(times) / len(times)
            results[(size, name)] = avg_time
            
            print(f"{name}: {avg_time:.6f} секунд")
        
        print(f"\nТестування на ВІДСОРТОВАНОМУ масиві ({size} елементів):")
        sorted_data = list(range(size))
        
        for name, func in algorithms.items():
            time_taken = measure_time(func, sorted_data)
            print(f"{name}: {time_taken:.6f} секунд")
    
    print("\n" + "="*50)
    print("АНАЛІЗ РЕЗУЛЬТАТІВ:")
    print("="*50)
    
    for size in sizes:
        print(f"\nДля {size} елементів:")
        times = {}
        for name in algorithms.keys():
            times[name] = results.get((size, name), 0)
        
        fastest = min(times, key=times.get)
        
        for name, time in times.items():
            if name == fastest:
                print(f"  * {name}: {time:.6f} сек (найшвидший)")
            else:
                print(f"    {name}: {time:.6f} сек")
    

if __name__ == "__main__":
    main()
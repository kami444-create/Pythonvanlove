print("поиск массива")
print("---------------------------")

# Функция поиска
def find_subarray(main_arr,sub_arr):
    len_main=len(main_arr)
    len_sub=len(sub_arr)
    
    # Проверки
    if len_sub == 0:
        return -2
    if len_sub > len_main:
        return -1
    
    # Перебираем главный массив
    for i in range(len_main-len_sub + 1):
        found = True
        # Сравниваем элементы
        for j in range(len_sub):
            if main_arr[i + j]!=sub_arr[j]:
                found = False
                break
        if found == True:
            return i
    return -3

# Функция поиска всех вхождений
def find_all(main_arr, sub_arr):
    len_main=len(main_arr)
    len_sub=len(sub_arr)
    result=[]
    
    if len_sub == 0 or len_sub>len_main:
        return result
    
    for i in range(len_main-len_sub + 1):
        if main_arr[i:i+len_sub]==sub_arr:
            result.append(i)
    return result

# Проверка
print("Проверка 1")
arr1 = [52, 52, 52, 52, 52]
arr2 = [52, 52]
print("Массив:",arr1)
print("Ищем:",arr2)
res = find_subarray(arr1,arr2)
if res >= 0:
    print("Нашли на позиции:", res)
else:
    print("Не нашли")

print("Проверка 2")
arr1 = [123, 232, 312, 123, 232, 312]
arr2 = [232, 312]
print("Массив:",arr1)
print("Ищем:",arr2)
res = find_all(arr1,arr2)
print("Нашли на позициях:",res)

print("Проверка 3")
arr1 = [5, 50, 500, 5000]
arr2 = [250, 500]
print("Массив:",arr1)
print("Ищем:",arr2)
res = find_subarray(arr1,arr2)
if res >= 0:
    print("Нашли на позиции:",res)
else:
    print("Не нашли")

# Ручной ввод
print("Ручной ввод")
main = input("Введите числа через пробел:")
sub = input("Введите подмассив через пробел:")

# Превращаем строки в списки
main_list = main.split()
sub_list = sub.split()

# Проверяем что ввели
if len(main_list) == 0 or len(sub_list) == 0:
    print("Ничего не ввели")
else:
    # Переводим в числа
    main_nums = []
    sub_nums = []
    for x in main_list:
        main_nums.append(int(x))
    for x in sub_list:
        sub_nums.append(int(x))
    
    # Ищем
    result = find_subarray(main_nums, sub_nums)
    if result >= 0:
        print("Нашли. Индекс:", result)
    else:
        print("Не нашли")

print("Готово")
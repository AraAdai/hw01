# # for n in range (1,32):
# #     if n % 2 == 1:
# #       continue
# #     print(n)
# # total = 0
# # for i in range (1, 10):
# #     total = total + i
# #     print (total)
# name = "Arman"
# # print(len(name)) 
def main():
    items = []
    print("Вводите позиции в формате: название цена количество (например: Хлеб 250 2)")
    print("Для завершения ввода нажмите Enter на пустой строке.\n")

    while True:
        line = input("> ").strip()
        
        # Пустая строка завершает ввод
        if not line:
            break

        parts = line.split()
        
        # Проверка 1: должно быть ровно 3 части
        if len(parts) != 3:
            print("Ошибка: нужно ввести ровно три части (название, цена и количество через пробел).")
            continue

        name, price_str, qty_str = parts

        # Проверка 2: цена и количество должны быть числами
        try:
            price = float(price_str)
            qty = int(qty_str)
        except ValueError:
            print("Ошибка: цена должна быть числом, а количество — целым числом.")
            continue

        # Проверка 3: цена >= 0 и количество > 0
        if price < 0:
            print("Ошибка: цена не может быть отрицательной.")
            continue
            
        if qty <= 0:
            print("Ошибка: количество должно быть больше 0.")
            continue

        items.append((name, price, qty))

    # Если ничего не ввели, чек не печатаем
    if not items:
        print("Чек пуст.")
        return

    print("\n" + "=" * 40)
    total = 0.0

    for name, price, qty in items:
        item_sum = price * qty
        total += item_sum
        print(f"{name} {qty} x {price:.2f} = {item_sum:.2f}")

    # Расчёт скидки
    if total >= 30000:
        discount = total * 0.10
    elif total >= 10000:
        discount = total * 0.05
    else:
        discount = 0.0

    to_pay = total - discount

    print("-" * 40)
    print(f"Итого: {total:.2f}")
    print(f"Скидка: {discount:.2f}")
    print(f"К оплате: {to_pay:.2f}")


if __name__ == "__main__":
    main()


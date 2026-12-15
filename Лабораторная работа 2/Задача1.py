money_capital = 20000  # Подушка безопасности
salary = 5000  # Ежемесячная зарплата
spend = 6000  # Траты за первый месяц
increase = 0.05  # Ежемесячный рост цен

# TODO Посчитайте количество  месяцев, которое можно протянуть без долгов
count = 0
need = spend - salary

while money_capital >= need:
    money_capital -= need
    count = count + 1
    spend = spend + spend * increase
    need = spend - salary

print("Количество месяцев, которое можно протянуть без долгов:", count)

# Однажды, посетив магазин канцелярских товаров, Вася купил X карандашей, Y ручек и Z фломастеров. Известно, что цена ручки на 2 рубля больше цены карандаша и на 7 рублей меньше цены фломастера. Также известно, что стоимость карандаша составляет 3 рубля. Требуется определить общую стоимость покупки.

numbers = input().split()


X, Y, Z = map(int, numbers)

pencil_price = 3                     #
pen_price = pencil_price + 2         
marker_price = pen_price + 7         

total_cost = (X * pencil_price) + (Y * pen_price) + (Z * marker_price)

print(total_cost)
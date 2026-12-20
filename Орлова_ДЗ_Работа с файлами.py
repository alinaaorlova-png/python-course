#1
file = open("Numbers.txt", "w") #режим записи
file.write("1,2,3,4,5")
file.close()

#2
import csv
stolbiki = ['books','author','year'] 
books_data = 'Братья Карамазовы', 'Ф. М. Достоевский', '1880'
with open('Books.csv', 'w', newline='') as file: 
    writer = csv.writer(file)
    writer.writerow(stolbiki)
    writer.writerow(books_data)

#3
import csv
title = input('Введите название книги: ') 
author = input('Введите автора: ')
year = input('Введите год написания: ') 
user_data = [title, author, year]
with open('Books.csv', 'a', newline='') as file: #открываем файл, данные будут добавляться в конец
    writer = csv.writer(file) 
    writer.writerow(user_data) #записываем список в файл
with open('Books.csv', 'r', newline='') as file: 
    reader = csv.reader(file) 
    for row in reader: 
        print(row)
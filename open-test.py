import csv
import os
import locale

def format_currency(value):
    return locale.currency(value,grouping=True)

def load_data(filename): 

    products = []           #lista

    with open(filename, 'r') as file:       #öppnar en fil med read-rättighet
        reader = csv.DictReader(file)
        
        for row in reader:

            id = int(row['id'])
            name = row['name']
            desc = row['desc']
            price = float(row['price'])
            quantity = int(row['quantity'])
            
            products.append(
                {                   
                    "id": id,       
                    "name": name,
                    "desc": desc,
                    "price": price,
                    "quantity": quantity
                }
            )
    return products

def save_data(filename, products):
    fieldnames = ['id', 'name', 'desc', 'price', 'quantity']
    with open(filename, 'w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        for product in products:
            writer.writerow(product)

#TODO: skriv en funktion som tar bort en specifik produkt med hjälp av id

os.system('cls')

locale.setlocale(locale.LC_ALL, 'sv_SE.UTF-8')  

products = load_data ('db_products.csv')
#TODO: hur gör man så funktionen load_data returnerar products istället?      #du lägger till products = load_data och returnar products
#TODO: gör så man kan se en numrerad lista som börjar på 1.

place = 1
for product in products:
    print(f"{place} | {product['name']} | {product['desc']} | {product['price']} | {product['quantity']}")
    place += 1

#TODO: skriv en funktion som retunerar en specifik produkt med hjälp av id    

choose = int(input("Hitta produkt(1), Tabort produkt(2), Lägg till produkt(3): "))

if choose == 1:
    while True:
        id = int(input("Vilken produkt vill du ha?(0 för att avsluta): "))
        #print (id)
        product = products[id -1]

        print(f"{product['name']} | {product['desc']} | {product['price']} | {product['quantity']}")
            # print("Produkt finns inte!")
        if id == 0:
            break
        
#TODO: skriv en funktion som tar bort en specifik produkt med hjälp av id

elif choose == 2:
    while True:
        id_remove = int(input("Vilken produk vill du ta bort(0 för att avsluta): "))
        removed_product = products.pop(id_remove - 1)
        print(f"Produkten {removed_product['name']} har tagits bort.")
        if id == 0:
            break
        
    possition = 1
    for product in products:
        print(f"Nya produkter\n{place} | {product['name']} | {product['desc']} | {product['price']} | {product['quantity']}")
        possition += 1
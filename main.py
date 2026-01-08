#Artur Zieliński - Rozdział 3.2

#Zadanie 1

shopping_list = {
    "piekarnia": "chleb",
    "warzywniak": "marchew",
    "supermarket": "mleko",
    "metalowy": "śrubki",
    "rowerowy": "dętka"                                 
}

print("Lista zakupów")
for shop, products in shopping_list.items():  
    text = (f'Idę do {shop.title()}, i kupuję tu następujące rzeczy:  {products.title()}')
    print(text)
x = len(shopping_list)
print(f"W sumie kupuję {x} produktów.")

print("Wszystkiego Najlepszego w Nowym Roku!")
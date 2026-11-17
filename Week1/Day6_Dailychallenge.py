#challnege1 letter index dictionary
word= input("Enter a word: ")
print (word)
word_dictionary= {}
i=0 

for letter in word:
   if letter in word_dictionary:
       word_dictionary[letter].append(i)
   else:
       word_dictionary[letter]=[i]
   i =i+1
print(word_dictionary)
    
#challenge2 Affordable items
items_purchase = {"Water": "$1", "Bread": "$3", "TV": "$1,000", "Fertilizer": "$20"}
wallet = "$300"
basket= []
wallet= wallet.replace("$", "")
wallet= wallet.replace(",", "")
wallet= int(wallet)

for item in items_purchase:
    price = items_purchase [item]

    price= price.replace ("$", "")
    price= price.replace(",", "")
    price= int(price)
    if price <= wallet:
        basket.append(item)
        wallet= wallet - price
    if basket == []:
        print("nothing")
    else:
        print(sorted(basket))
        

items_purchase = {"Apple": "$4", "Honey": "$3", "Fan": "$14", "Bananas": "$4", "Pan": "$100", "Spoon": "$2"}
wallet = "$100"

def clean_money(amount):
    return int(amount.replace ("$", "").replace(",",""))
wallet= clean_money (wallet)

for item in items_purchase:
    price = clean_money(items_purchase[item])

    if price <= wallet:
        basket.append(item)
        wallet = wallet - price

if basket == []:
    print("Nothing")
else:
    print(sorted(basket))

print("\n")
# -----------------  Task 1  ------------------- 

p1_name = "Galaxy Buds"
p1_price = 89.99
p1_qty = 12
p1_cat ="Audio"

p2_name = "SmartWatch S"
p2_price = 249.50
p2_qty = 3
p2_cat = "Wearable"

p3_name = "Power Bank 20K"
p3_price = 34.90
p3_qty = 40
p3_cat = "Accessory"

print(f"Product: {p1_name} Price: {p1_price:.2f} Qty: {p1_qty} Category: {p1_cat}") # Product: Galaxy Buds Price: 89.99 Qty: 12 Category: Audio
print(f"Product: {p2_name} Price: {p2_price:.2f} Qty: {p2_qty} Category: {p2_cat}") # Product: SmartWatch S Price: 249.50 Qty: 3 Category: Wearable
print(f"Product: {p3_name} Price: {p3_price:.2f} Qty: {p3_qty} Category: {p3_cat}") # Product: Power Bank 20K Price: 34.90 Qty: 40 Category: Accessory

product_id = input("Enter Product ID : ")

if (product_id.isdigit()):
    product_id = int(product_id)

    if (product_id==1):  # In Stock
        if (p1_qty<5):
            print("Low Stock")
        else:
            print("In Stock")
    elif (product_id==2): # Low Stock
        if (p2_qty<5):
            print("Low Stock") 
        else:
            print("In Stock")
    elif (product_id==3):  # In Stock
        if (p3_qty<5): 
            print("Low Stock")
        else:
            print("In Stock")

else:
    print("Enter Valid ID")


print("\n\n")
# -----------------  Task 2  -------------------  

products = [{"name":p1_name,"price":p1_price,"qty":p1_qty,"category":p1_cat},
            {"name":p2_name,"price":p2_price,"qty":p2_qty,"category":p2_cat}
            ,{"name":p3_name,"price":p3_price,"qty":p3_qty,"category":p3_cat}]


totalValue =  sum([product["price"]*product["qty"] for product in products]) # Total = 3224.38

for index,product in enumerate(products,start=1):
    print(f"{index}. {product['name']} --- ${product['price']} --- {product['qty']} --- {product['category']}") #1. Galaxy Buds --- $89.99 --- 12 --- Audio
                                                                                                                #2. SmartWatch S --- $249.5 --- 3 --- Wearable
                                                                                                                #3. Power Bank 20K --- $34.9 --- 40 --- Accessory

above50 = list(filter(lambda item:item["price"]>50,products))
print("Products above $50 -->",above50) # [{'name': 'Galaxy Buds', 'price': 89.99, 'qty': 12, 'category': 'Audio'}, {'name': 'SmartWatch S', 'price': 249.5, 'qty': 3, 'category': 'Wearable'}]

sortedproducts = sorted(products,key=lambda item:item["price"],reverse=True)
print("Sorted Products With Prices:",sortedproducts) #[{'name': 'SmartWatch S', 'price': 249.5, 'qty': 3, 'category': 'Wearable'}, {'name': 'Galaxy Buds', 'price': 89.99, 'qty': 12, 'category': 'Audio'}, {'name': 'Power Bank 20K', 'price': 34.9, 'qty': 40, 'category': 'Accessory'}]


print("\n\n")
# -----------------  Task 3  ------------------- 


class myProduct():
    def __init__(self,name,price,qty):
        self.name = name
        self.price = price
        self.qty = qty

    def apply_discount(self,precent):
        self.price -= self.price* (precent/100)
        print(f"DiscountedPrice: {self.price}")

    def __str__(self):
        return f"{self.name} - ${self.price} {self.qty} (in stock)"
class Electronics(myProduct):
    def __init__(self, name, price, qty,warranty_months):
        super().__init__(name, price, qty)
        self.warranty_months = warranty_months

    def __str__(self):
        return f"{self.name} - ${self.price:.2f} {self.qty} (in stock) | Warranty: {self.warranty_months} months"

product1 = Electronics(p1_name,p1_price,p1_qty,warranty_months=12) # Galaxy Buds - $89.99 12 (in stock) | Warranty: 12 months
print("Products 1:",product1)

product2 = Electronics(p2_name,p2_price,p2_qty,warranty_months=24) # SmartWatch S - $249.50 3 (in stock) | Warranty: 24 months
print("Products 2:",product2)

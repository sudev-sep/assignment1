customer_name = input("Enter customer  name: ")
product_name = input("Enter product name: ")
product_price = float(input("Enter product price: "))
quantity = int(input("Enter quantity: "))

if product_price > 0 and quantity > 0:
    subtotal = product_price * quantity
    if subtotal >= 10000:
        discount_percentage = 25
    elif subtotal >= 5000:
        discount_percentage = 20
    elif subtotal >= 3000:
        discount_percentage = 15
    elif subtotal >= 1000:
        discount_percentage = 10
    else:
        discount_percentage = 0

    discount_amount = (subtotal * discount_percentage) / 100
    tax_percentage = 5
    taxable_amount = subtotal - discount_amount
    tax_amount = (taxable_amount * tax_percentage) / 100
    final_amount = taxable_amount + tax_amount
    
    print('======================================')
    print('             SHOPPING BILL          ')
    print('======================================')
    print(f"Customer : {customer_name}")
    print(f"Product : {product_name}")
    print(f"unit Price: {product_price:.2f}")
    print(f"Quantity: {quantity}")
    print('---------------------------------------')
    print(f"Subtotal: {subtotal:.2f}")
    print(f"Discount percentage({discount_percentage}%")
    print(f"Discount Amount ({discount_percentage}%): {discount_amount:.2f}")
    print(f"Taxable Amount: {taxable_amount:.2f}")
    print(f"Tax percentage ({tax_percentage}%")
    print(f"Tax Amount ({tax_percentage}%): {tax_amount:.2f}")
    print('------------------------------------------')
    print(f"Final Amount: {final_amount:.2f}")
    print('======================================')
    print('         Thank you for shopping!            ')
    print('======================================')

else:
    print("Invalid price or quantity")
    



    

    
    
    
    
    
    


    
    
    

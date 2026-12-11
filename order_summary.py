from orders_data import orders

def summarize_orders(orders ,selected_status) : 
    order_count = 0
    total_amount = 0 
    

    for order in orders : 
        if order["status"] == selected_status :
         order_count += 1
         total_amount += order["order_total"]

    return {

        "order count" : order_count ,
        "total amount eur" : total_amount ,
        }

    
result1 = summarize_orders(orders,"completed")
result2 = summarize_orders(orders,"cancelled")
print(result1)
print(result2)
                       
from pyscript import document, display


def toggle_info(e):
    output = document.getElementById("output")
    btn = document.getElementById("show-btn")

    if btn.innerText == "Show Info":
        yearfounded = 2025
        description = "This is a Filipino-Turkish restaurant specializing in delicious shawarma and kebabs."
        message = f"Welcome to our restaurant! We were founded in {yearfounded}. {description}"
        output.innerHTML = ""  
        output.style.display = "inline-block"
        display(message, target="output")
        btn.innerText = "Hide Info"
    else:
        output.style.display = "none"
        output.innerHTML = ""  
        btn.innerText = "Show Info"

menu_prices = [
    {"id": "BeefShawarma", "item": "Beef Shawarma Wrap", "price": 234.99},
    {"id": "BeefKebab", "item": "3pc Beef Kebab", "price": 264.99},
    {"id": "MeatLoversShawarma", "item": "Meat Lovers Shawarma", "price": 264.99},
    {"id": "MoussakaMelt", "item": "Moussaka Melt with Pita Bread", "price": 214.99},
    {"id": "Hummus", "item": "Hummus with Pita Bread", "price": 199.99}
]

tax_rate = 0.08

def process_order(event=None):
    name = document.getElementById("cust_name").value
    address = document.getElementById("cust_address").value
    contact = document.getElementById("cust_contact").value

    total = 0
    ordered_items = []

    for menu in menu_prices:
        element = document.getElementById(menu["id"])
        if element.checked:
            ordered_items.append(f"{menu['item']} – ₱{menu['price']}")
            total += menu["price"]

    total_with_tax = total + (total * tax_rate)

    if not ordered_items:
        summary = "<p style='color:red;'>No items selected!</p>"
    else:
        summary = f"""
        <h4>Order Summary</h4>
        <p><b>Name:</b> {name}</p>
        <p><b>Address:</b> {address}</p>
        <p><b>Contact:</b> {contact}</p>
        <p><b>Items Ordered:</b><br> {'<br>'.join(ordered_items)}</p>
        <p><b>Subtotal:</b> ₱{total}</p>
        <p><b>Total with Tax:</b> ₱{total_with_tax:.2f}</p>

        <p> Thank you for ordering from Skibidi Shawarma!</p>
        <p> We hope to see you again soon!😎</p>
        """
    document.getElementById("order_summary").innerHTML = summary
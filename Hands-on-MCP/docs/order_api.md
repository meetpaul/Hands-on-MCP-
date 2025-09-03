# Order API

```python
orders = {}

def create_order(order_id, product, qty):
    orders[order_id] = {"product": product, "qty": qty, "status": "created"}
    return orders[order_id]
```

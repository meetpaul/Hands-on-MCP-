# Inventory API

```python
inventory = {"apple": 100, "banana": 50}

def check_stock(item):
    return {"item": item, "available": inventory.get(item, 0)}
```

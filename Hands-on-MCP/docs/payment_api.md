# Payment API

```python
from flask import Flask, request

app = Flask(__name__)

@app.route('/pay', methods=['POST'])
def pay():
    data = request.json
    return {"status": "success", "transaction_id": "txn_12345", "amount": data['amount']}
```

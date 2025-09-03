# Auth API

```python
import jwt, datetime

SECRET = "mysecret"

def generate_token(user_id):
    return jwt.encode({"user_id": user_id, "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=1)}, SECRET, algorithm="HS256")
```

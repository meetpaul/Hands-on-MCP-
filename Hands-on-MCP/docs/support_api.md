# Support API

```python
tickets = []

def create_ticket(user_id, issue):
    ticket = {"id": len(tickets)+1, "user_id": user_id, "issue": issue, "status": "open"}
    tickets.append(ticket)
    return ticket
```

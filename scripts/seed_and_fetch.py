# Usage:
# python manage.py shell < scripts/seed_and_fetch.py
from customers.models import Customer
import requests, random

for i in range(10):
    Customer.objects.create(name=f'Test {i}', email=f'test{i}@example.com', age=random.randint(20,50))

r = requests.get('https://jsonplaceholder.typicode.com/posts/1')
print(r.json())

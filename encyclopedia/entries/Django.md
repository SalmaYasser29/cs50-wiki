# Django
Django is a **Python web framework**.

## Advantages
- Built-in admin panel
- ORM for database interaction
- Strong community support

## Example
```python
from django.http import HttpResponse

def index(request):
    return HttpResponse("Hello, world!")
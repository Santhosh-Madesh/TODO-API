# TODO API

A RESTful API built with Django and Django REST Framework for managing TODO items. This API allows you to create, read, update, and delete TODO items, as well as filter them by their completion status.

## Features

- ✅ Create new TODO items
- 📋 List all TODO items
- 🔍 Get a specific TODO item by ID
- ✏️ Update existing TODO items
- 🗑️ Delete TODO items
- 📊 Filter todos by status (pending/completed)

## Tech Stack

- **Django 5.2.7** - Web framework
- **Django REST Framework** - REST API toolkit
- **SQLite** - Database (default Django database)

## Project Structure

```
TODO-API/
├── TODOAPI/
│   ├── API/                 # Main application
│   │   ├── models.py       # Todo model definition
│   │   ├── views.py        # API view classes
│   │   ├── serializer.py  # Serializers for API
│   │   ├── urls.py        # URL routing
│   │   └── migrations/    # Database migrations
│   ├── TODOAPI/           # Project settings
│   │   ├── settings.py    # Django settings
│   │   └── urls.py        # Root URL configuration
│   ├── db.sqlite3         # SQLite database file
│   └── manage.py          # Django management script
└── requirements.txt        # Python dependencies
```

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Steps

1. **Clone the repository** (or navigate to the project directory)

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**:
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

5. **Run migrations**:
   ```bash
   cd TODOAPI
   python manage.py migrate
   ```

6. **Create a superuser** (optional, for Django admin):
   ```bash
   python manage.py createsuperuser
   ```

7. **Run the development server**:
   ```bash
   python manage.py runserver
   ```

The API will be available at `http://127.0.0.1:8000/`

## API Endpoints

Base URL: `http://127.0.0.1:8000/api/`

### 1. List All Todos / Create Todo
- **URL**: `/api/todo/`
- **Methods**: 
  - `GET` - Retrieve all todos
  - `POST` - Create a new todo

**GET Response Example**:
```json
[
    {
        "id": 1,
        "title": "Complete project",
        "status": false
    },
    {
        "id": 2,
        "title": "Review code",
        "status": true
    }
]
```

**POST Request Example**:
```json
{
    "title": "New task",
    "status": false
}
```

### 2. Get/Update/Delete Specific Todo
- **URL**: `/api/todo/<id>/`
- **Methods**:
  - `GET` - Retrieve a specific todo
  - `PUT` - Update a specific todo
  - `DELETE` - Delete a specific todo

**PUT Request Example**:
```json
{
    "title": "Updated task",
    "status": true
}
```

**DELETE Response Example**:
```json
{
    "message": "Todo deleted successfully"
}
```

### 3. Get Pending Todos
- **URL**: `/api/todo/pending/`
- **Method**: `GET`
- **Description**: Returns all todos with `status=false`

### 4. Get Completed Todos
- **URL**: `/api/todo/done/`
- **Method**: `GET`
- **Description**: Returns all todos with `status=true`

## Data Model

### Todo

| Field   | Type      | Description                    |
|---------|-----------|--------------------------------|
| id      | Integer   | Primary key (auto-generated)   |
| title   | String    | Todo item title (max 200 chars)|
| status  | Boolean   | Completion status (default: false) |

## Usage Examples

### Using cURL

**Create a new todo**:
```bash
curl -X POST http://127.0.0.1:8000/api/todo/ \
  -H "Content-Type: application/json" \
  -d '{"title": "Learn Django REST Framework", "status": false}'
```

**Get all todos**:
```bash
curl http://127.0.0.1:8000/api/todo/
```

**Update a todo**:
```bash
curl -X PUT http://127.0.0.1:8000/api/todo/1/ \
  -H "Content-Type: application/json" \
  -d '{"title": "Learn Django REST Framework", "status": true}'
```

**Delete a todo**:
```bash
curl -X DELETE http://127.0.0.1:8000/api/todo/1/
```

**Get pending todos**:
```bash
curl http://127.0.0.1:8000/api/todo/pending/
```

### Using Python (requests library)

```python
import requests

base_url = "http://127.0.0.1:8000/api/todo/"

# Create a todo
response = requests.post(base_url, json={
    "title": "New task",
    "status": False
})
print(response.json())

# Get all todos
response = requests.get(base_url)
print(response.json())

# Update a todo
response = requests.put(f"{base_url}1/", json={
    "title": "Updated task",
    "status": True
})
print(response.json())

# Delete a todo
response = requests.delete(f"{base_url}1/")
print(response.json())
```

## Django Admin

Access the Django admin panel at `http://127.0.0.1:8000/admin/` to manage todos through the web interface. You'll need to create a superuser first using `python manage.py createsuperuser`.

## Error Handling

The API returns appropriate HTTP status codes:
- `200 OK` - Successful GET/PUT/DELETE requests
- `201 Created` - Successful POST request
- `400 Bad Request` - Validation errors
- `404 Not Found` - Todo not found
- `500 Internal Server Error` - Server errors

Error response format:
```json
{
    "error": "Error message here"
}
```

## Development

### Running Tests

```bash
python manage.py test
```

### Creating Migrations

If you modify the models:
```bash
python manage.py makemigrations
python manage.py migrate
```

## License

This project is open source and available for use.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.


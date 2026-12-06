# API Documentation
## Book Store Management System

### 1. Introduction
The Book Store Management System is a web-based application developed using Python Flask. It manages book inventory, customer accounts, shopping carts, sales, and administrative operations.

### 2. Technologies Used
- Python Flask – Backend development
- HTML, CSS and Bootstrap – Frontend development
- SQLite / MySQL – Database management
- Render – Cloud deployment and hosting

### 3. Application Routes

The application uses Flask routes to handle browser requests.

| Route | HTTP Method | Purpose |
|---|---|---|
| `/` | GET | Display book catalogue |
| `/register` | GET, POST | Customer registration |
| `/login` | GET, POST | User authentication |
| `/logout` | GET | User logout |
| `/cart` | GET, POST | Shopping cart |
| `/staff/pos` | GET, POST | Point of Sale |
| `/manager/reports` | GET | Sales reports |
| `/manager/stock` | GET | Inventory management |
| `/admin` | GET | Admin dashboard |
| `/wishlist` | GET | View wishlist |

### 4. REST API Status

The current project primarily uses traditional Flask web routes that process HTTP requests and return HTML pages using Flask templates.

Separate REST API endpoints that return JSON responses have not been implemented in the current version.

### 5. Deployment Information

**Platform:** Render

**Live Application:**  
https://book-store-management-yniy.onrender.com

### 6. Conclusion

The Book Store Management System uses Flask server-side routing to connect its frontend, backend, and database operations. Dedicated REST API development is not included in the current implementation.

**REST API Status: Not Applicable.**
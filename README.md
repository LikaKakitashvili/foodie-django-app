# 🍽️ Foodie - Recipe Sharing Platform

A beautiful, modern Django web application for sharing and discovering delicious recipes. Built with Django, Bootstrap, and a passion for food!

![Django](https://img.shields.io/badge/Django-5.2.5-green)
![Python](https://img.shields.io/badge/Python-3.13-blue)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-purple)
![License](https://img.shields.io/badge/License-MIT-yellow)

## ✨ Features

### 🎯 Core Functionality

- **Recipe Management** - Create, edit, and delete recipes with photos
- **Category Organization** - Organize recipes by categories (Desserts, Main Course, etc.)
- **User Authentication** - Secure registration and login system
- **User Profiles** - Customizable user profiles with photos
- **Recipe Favorites** - Save and manage favorite recipes
- **Search Functionality** - Search recipes by name, ingredients, or description
- **Comments System** - Leave comments and feedback on recipes

### 🎨 Modern UI/UX

- **Responsive Design** - Works perfectly on desktop, tablet, and mobile
- **Beautiful Styling** - Modern pink-themed design with smooth animations
- **Interactive Elements** - Hover effects, smooth transitions, and visual feedback
- **User-Friendly Forms** - Intuitive forms with proper validation and error handling
- **Professional Layout** - Clean, organized interface with consistent theming

### 🔧 Technical Features

- **Django Admin** - Full admin interface for content management
- **Image Upload** - Recipe and profile photo uploads with proper handling
- **Form Validation** - Client-side and server-side validation
- **Security** - CSRF protection, secure authentication, and proper permissions
- **Feedback System** - User feedback collection and review system

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- Git

### Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/yourusername/foodie.git
   cd foodie
   ```

2. **Create a virtual environment**

   ```bash
   python -m venv venv

   # On Windows
   venv\Scripts\activate

   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Set up the database**

   ```bash
   python manage.py migrate
   ```

5. **Create a superuser**

   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server**

   ```bash
   python manage.py runserver
   ```

7. **Open your browser**
   Navigate to `http://127.0.0.1:8000/` to see the application!

## 📁 Project Structure

```
foodie/
├── accounts/                 # User authentication and profiles
│   ├── models.py            # User profile model
│   ├── views.py             # Registration, login, profile views
│   ├── forms.py             # User registration and profile forms
│   └── templates/           # Authentication templates
├── foodie_app/              # Main application
│   ├── models.py            # Category model
│   ├── views.py             # Home page and category views
│   ├── forms.py             # Category and recipe forms
│   └── templates/           # Main app templates
├── recipes/                 # Recipe management
│   ├── models.py            # Recipe model
│   ├── views.py             # Recipe CRUD operations
│   ├── forms.py             # Recipe forms
│   └── templates/           # Recipe templates
├── comments/                # Comments system
│   ├── models.py            # Comment model
│   ├── views.py             # Comment views
│   └── forms.py             # Comment forms
├── sandbox/                 # Feedback system
│   ├── models.py            # Feedback model
│   ├── views.py             # Feedback views
│   └── templates/           # Feedback templates
├── static/                  # Static files (CSS, JS, images)
├── media/                   # User uploaded files
├── templates/               # Base templates
├── manage.py                # Django management script
└── requirements.txt         # Python dependencies
```

## 🎯 Usage Guide

### For Users

#### Getting Started

1. **Register** - Create a new account with email and username
2. **Login** - Access your personalized dashboard
3. **Browse Recipes** - Explore recipes by category or search
4. **Create Recipes** - Share your favorite recipes with the community

#### Creating Recipes

1. Navigate to "Add Recipe" from the navbar
2. Fill in recipe details:
   - Recipe name and description
   - Ingredients list
   - Step-by-step directions
   - Upload a photo (optional)
   - Select category
3. Save and share with the community!

#### Managing Favorites

- Click the heart icon on any recipe to add/remove from favorites
- View all your favorites in "My Cookbook"
- Organize your personal recipe collection

### For Administrators

#### Admin Panel Access

1. Create a superuser account
2. Navigate to `/admin/`
3. Manage users, recipes, categories, and comments

#### Content Management

- **Users** - Manage user accounts and permissions
- **Recipes** - Moderate and manage recipe content
- **Categories** - Add, edit, or remove recipe categories
- **Comments** - Moderate user comments and feedback

## 🛠️ Configuration

### Environment Variables

Create a `.env` file in the project root:

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
```

### Database Configuration

The application uses SQLite by default. To use PostgreSQL or MySQL:

1. Install the appropriate database adapter:

   ```bash
   # For PostgreSQL
   pip install psycopg2-binary

   # For MySQL
   pip install mysqlclient
   ```

2. Update `settings.py` with your database configuration

### Media Files

Ensure your web server is configured to serve media files in production:

```python
# In settings.py
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
```

## 🎨 Customization

### Theme Colors

The application uses a pink theme. To customize colors, update the CSS variables in templates:

```css
:root {
  --primary-color: #ff8da1;
  --secondary-color: #ff69b4;
  --success-color: #28a745;
  --danger-color: #dc3545;
}
```

### Adding New Features

1. Create a new Django app: `python manage.py startapp app_name`
2. Add the app to `INSTALLED_APPS` in `settings.py`
3. Create models, views, and templates
4. Update URL patterns

## 🧪 Testing

Run the test suite:

```bash
python manage.py test
```

Run specific app tests:

```bash
python manage.py test accounts
python manage.py test recipes
```

## 🚀 Deployment

### Production Checklist

- [ ] Set `DEBUG = False`
- [ ] Configure `ALLOWED_HOSTS`
- [ ] Set up proper database
- [ ] Configure static file serving
- [ ] Set up media file serving
- [ ] Configure email settings
- [ ] Set up logging
- [ ] Use environment variables for secrets

### Heroku Deployment

1. Install Heroku CLI
2. Create `Procfile`:
   ```
   web: gunicorn foodie.wsgi
   ```
3. Deploy:
   ```bash
   git add .
   git commit -m "Deploy to Heroku"
   git push heroku main
   ```

## 🤝 Contributing

We welcome contributions! Here's how to get started:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Make your changes
4. Add tests for new functionality
5. Commit your changes: `git commit -m "Add feature"`
6. Push to the branch: `git push origin feature-name`
7. Submit a pull request

### Development Guidelines

- Follow PEP 8 Python style guide
- Write meaningful commit messages
- Add docstrings to functions and classes
- Include tests for new features
- Update documentation as needed

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Django community for the excellent framework
- Bootstrap for the responsive UI components
- FontAwesome for the beautiful icons
- All contributors and users who help improve this project

## 📞 Support

If you encounter any issues or have questions:

1. Check the [Issues](https://github.com/yourusername/foodie/issues) page
2. Create a new issue with detailed information
3. Contact the maintainers

## 🔮 Roadmap

### Upcoming Features

- [ ] Recipe rating system
- [ ] Advanced search filters
- [ ] Recipe collections
- [ ] Social sharing
- [ ] Mobile app
- [ ] Recipe nutrition information
- [ ] Cooking timer integration
- [ ] Recipe scaling calculator

---

**Made with ❤️ for food lovers everywhere!**

Happy cooking! 🍳👨‍🍳👩‍🍳

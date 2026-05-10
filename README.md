<<<<<<< HEAD
# Full-Stack-E-Commerce-
=======
# ShopVerse - Premium Full Stack E-commerce Platform

ShopVerse is a modern, production-ready e-commerce platform built with Django. It features a premium UI/UX design with glassmorphism, dark mode, and seamless payment integration.

## 🚀 Features

- **Authentication**: Custom user model, social login ready (via django-allauth), profile management.
- **Product Module**: Category-based browsing, advanced filtering, search, and product galleries.
- **Shopping Cart**: Real-time updates, guest session support, and cart persistence.
- **Checkout & Payments**: Secure checkout flow with **Razorpay** integration and signature verification.
- **Dashboards**: 
  - **User**: Order tracking and profile management.
  - **Admin**: Sales analytics with interactive charts (Chart.js).
- **Modern UI**: Fully responsive, glassmorphism cards, dark/light mode toggle, and smooth animations.
- **SEO Ready**: Semantic HTML, meta tags, and optimized structure.

## 🛠️ Tech Stack

- **Backend**: Django 5.x
- **Frontend**: Tailwind CSS, Alpine.js, HTML5, CSS3
- **Database**: SQLite (Dev), PostgreSQL (Prod ready)
- **Payments**: Razorpay SDK
- **Styling**: Custom Glassmorphism System

## 📦 Installation

1. **Clone the repository**:
   ```bash
   git clone <repo-url>
   cd shopverse
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Environment Variables**:
   Copy `.env.example` to `.env` and fill in your details:
   ```bash
   cp .env.example .env
   ```

4. **Run Migrations & Seed Data**:
   ```bash
   python manage.py migrate
   python manage.py seed_data
   ```

5. **Create Superuser**:
   ```bash
   python manage.py createsuperuser
   ```
   *(Or use default: admin@shopverse.com / admin123)*

6. **Start Development Server**:
   ```bash
   python manage.py runserver
   ```

## 💳 Payment Setup

To enable Razorpay:
1. Sign up at [Razorpay](https://razorpay.com/).
2. Get your `Key ID` and `Key Secret` from the dashboard.
3. Add them to your `.env` file.

## 🚀 Deployment

### GitHub & Render/Railway
1. Push your code to GitHub.
2. Connect your repository to Render or Railway.
3. Add environment variables in the platform dashboard.
4. Set the build command: `pip install -r requirements.txt`
5. Set the start command: `gunicorn shopverse.wsgi`

## 📄 License
This project is licensed under the MIT License.
>>>>>>> 3188af9 (Updated Full Stack E-Commerce project)

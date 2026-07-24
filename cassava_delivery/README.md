# RootLine — Cassava Booking & Delivery

A Django site where customers book a quantity of cassava, a staff member accepts and assigns
a driver, and the truck delivers straight to the customer's address.

## What's included

**Frontend pages** (server-rendered Django templates, no build step needed):
- **Home** — hero, order-journey tracker, featured products, stats
- **Products & Price** — full price list with add-to-cart quantity selectors
- **About** — how the booking-to-delivery process works
- **Contact** — contact form (saved to the database + visible in admin)
- **Cart** — editable quantities, remove items, running total
- **Checkout** — delivery details form + order summary
- **Order confirmation** — booking number and a live status tracker

**Backend (Django)**:
- `core` app — home/about/contact pages, `ContactMessage` model
- `products` app — `Product` model (name, variety, unit, price, min order qty, availability)
- `orders` app — session-based cart, `Order`/`OrderItem`/`Driver` models, checkout flow

**Order lifecycle** (managed from the Django admin):
`Pending review → Accepted → Loaded on truck → In transit → Delivered` (or `Cancelled`).
Staff accept an order, assign a `Driver`, and update the status — the customer's confirmation
page reflects the current step automatically.

## Setup

```bash
python3 -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt

python manage.py migrate
python manage.py createsuperuser  # create your admin login
python manage.py seed_products    # optional: adds 4 sample cassava products

python manage.py runserver
```

Visit:
- Site: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/

## Deploying the demo to Render

This repository includes a [ender.yaml](../render.yaml) Blueprint that creates a web
service and a managed PostgreSQL database. Push the repository to GitHub, then in Render
select **New +** → **Blueprint**, connect the repository, and apply the Blueprint.

Render runs migrations, collects static files, and seeds the sample products during each
deploy. It generates the Django secret and database connection automatically. After the
first deploy, create an admin user from the Render Shell:

`ash
python manage.py createsuperuser
`

The generated service accepts its *.onrender.com URL. If you attach a custom domain, add
both it and its HTTPS origin to DJANGO_ALLOWED_HOSTS and DJANGO_CSRF_TRUSTED_ORIGINS in
the Render dashboard, then redeploy.

## Managing the business day-to-day (in `/admin/`)

- **Products**: add/edit cassava products, prices, units (per bag, per kg, per bundle), and
  minimum order quantities. Toggle `is_available` to hide something from the price list.
- **Orders**: see every booking, its items, and total. Change `status` and assign a `driver`
  inline — no code needed.
- **Drivers**: keep a roster of drivers and their truck plate/capacity.
- **Contact messages**: submissions from the Contact page land here; mark them resolved once handled.

## Notes on how it's built

- The cart is stored in the Django session, so customers can book without creating an account.
- `settings.py` has a few constants you'll want to update for your business: `COMPANY_NAME`,
  `COMPANY_PHONE`, `COMPANY_EMAIL`, `COMPANY_ADDRESS`, and `DELIVERY_FEE`.
- Styling is a single stylesheet at `static/css/style.css` using CSS custom properties, so you
  can re-theme colors/type by editing the `:root` block.
- Product photos are optional (`Product.image`) — until you upload real ones, the site shows a
  simple placeholder tile.
- This ships with Django's default SQLite database, which is fine for development. For
  production, switch `DATABASES` in `settings.py` to Postgres/MySQL, set `DEBUG = False`,
  configure `ALLOWED_HOSTS`, and serve static files properly (e.g. WhiteNoise or a CDN).

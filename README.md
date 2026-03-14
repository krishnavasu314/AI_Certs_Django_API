# Modular Entity & Mapping API (APIView + drf-yasg)

Backend for Vendors, Products, Courses, Certifications and their mappings using Django, DRF with `APIView` only, and `drf-yasg`.

## Setup
- Create a virtual environment: `python -m venv envi`
- Activate it on Windows: `envi\Scripts\activate`
- Install dependencies: `pip install django==6.0.3 djangorestframework==3.16.1 drf-yasg==1.21.15`
- Run migrations: `python manage.py migrate`
- Start the server: `python manage.py runserver`

## Installed Apps
- Master apps: `vendor`, `product`, `course`, `certification`
- Mapping apps: `vendor_product_mapping`, `product_course_mapping`, `course_certification_mapping`
- Shared app: `common`

## API Roots
- `/api/vendors/` and `/api/vendors/<id>/`
- `/api/products/` and `/api/products/<id>/`
- `/api/courses/` and `/api/courses/<id>/`
- `/api/certifications/` and `/api/certifications/<id>/`
- `/api/vendor-product-mappings/` and `/api/vendor-product-mappings/<id>/`
- `/api/product-course-mappings/` and `/api/product-course-mappings/<id>/`
- `/api/course-certification-mappings/` and `/api/course-certification-mappings/<id>/`

## Filtering
- All list APIs support `?is_active=true|false`
- Mapping list APIs also support foreign key filters such as `?vendor_id=1`, `?product_id=2`, and `?course_id=3`

## Documentation
- Swagger UI: `/swagger/`
- ReDoc: `/redoc/`
- Raw schema: `/swagger.json` or `/swagger.yaml`

## API Usage Examples
- Create vendor: `POST /api/vendors/` with `{"name":"Vendor A","code":"VEN-A","description":"Demo","is_active":true}`
- Create product: `POST /api/products/` with `{"name":"Product A","code":"PROD-A","description":"Demo","is_active":true}`
- Filter mappings: `GET /api/vendor-product-mappings/?vendor_id=1`
- Retrieve docs: `GET /swagger/` or `GET /redoc/`

## Validation
- Unique `code` for all master entities
- Duplicate mapping prevention for each pair
- Only one `primary_mapping=True` per parent entity
- Foreign key existence checks on create and update

## Notes
- All endpoints are implemented with `APIView`
- No ViewSets, mixins, generic views, or routers are used
- Each app contains its own `models.py`, `serializers.py`, `views.py`, `urls.py`, and `admin.py`

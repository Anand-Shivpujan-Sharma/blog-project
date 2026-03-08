from blog.models import Category, Blog
from django.contrib.auth.models import User
from django.core.files import File
from django.utils.text import slugify
import os

# Image Path
image_path = r"C:\Users\Thin\Pictures\364-3642004_kawasaki-ninja-zx6r-636-superbike-png-image-super.png"

# Make sure user exists
author = User.objects.first()

# Create 10 different categories
categories = [
    "Sports Bikes",
    "Adventure Bikes",
    "Cruiser Bikes",
    "Electric Bikes",
    "Classic Bikes",
    "Racing Bikes",
    "Street Bikes",
    "Touring Bikes",
    "Superbikes",
    "Offroad Bikes"
]

for i in range(10):
    # Create Category
    category, created = Category.objects.get_or_create(
        category_name=categories[i]
    )

    # Create Blog
    with open(image_path, 'rb') as img_file:
        blog = Blog(
            title=f"Bike Blog {i+1}",
            slug=slugify(f"Bike Blog {i+1}"),
            category=category,
            author=author,
            short_description=f"This is short description for blog {i+1}",
            blog_body=f"This is full detailed blog body content for blog {i+1}",
            status="Published",
            is_featured=True
        )

        blog.featured_image.save(
            f"bike_{i+1}.png",
            File(img_file),
            save=True
        )

print("✅ 10 Blogs Created Successfully")
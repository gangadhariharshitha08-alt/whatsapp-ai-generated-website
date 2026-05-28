import os
import shutil

from jinja2 import (
    Environment,
    FileSystemLoader
)


def build_website(data):

    website_type = data.get(
        "type",
        "portfolio"
    )

    # TYPE MAPPING
    if website_type in [
        "bakery",
        "shop",
        "ecommerce"
    ]:
        website_type = "store"

    if website_type in [
        "hotel",
        "cafe",
        "food"
    ]:
        website_type = "restaurant"

    business_name = data.get(
        "business_name",
        "website"
    )

    folder_name = (
        business_name
        .lower()
        .replace(" ", "-")
    )

    template_path = (
        f"generator/templates/{website_type}"
    )

    output_path = (
        f"temp_sites/{folder_name}"
    )

    # DELETE OLD
    if os.path.exists(output_path):

        shutil.rmtree(output_path)

    os.makedirs(output_path)

    env = Environment(
        loader=FileSystemLoader(
            template_path
        )
    )

    template = env.get_template(
        "index.html"
    )

    html_output = template.render(

        business_name=data.get(
            "business_name",
            "My Website"
        ),

        tagline=data.get(
            "tagline",
            "Professional Website"
        ),

        description=data.get(
            "description",
            "AI Generated Website"
        )
    )

    with open(
        f"{output_path}/index.html",
        "w",
        encoding="utf-8"
    ) as file:

        file.write(html_output)

    shutil.copy(
        f"{template_path}/styles.css",
        f"{output_path}/styles.css"
    )

    return output_path

from jinja2 import Environment, FileSystemLoader
import os

def generate_html(data, filename):
    env = Environment(loader=FileSystemLoader("app/templates"))
    template = env.get_template("site.html")
    output = template.render(**data)

    sites_dir = os.path.join("app", "sites")
    os.makedirs(sites_dir, exist_ok=True)
    with open(os.path.join(sites_dir, filename), "w", encoding="utf-8") as f:
        f.write(output)

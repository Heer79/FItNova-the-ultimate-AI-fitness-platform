import os
import glob

app_dirs = glob.glob(r'd:\FITNESS WEB APLICATION\apps\*\apps.py')
for file_path in app_dirs:
    with open(file_path, 'r') as f:
        content = f.read()
    app_name = os.path.basename(os.path.dirname(file_path))
    content = content.replace(f"name = '{app_name}'", f"name = 'apps.{app_name}'")
    with open(file_path, 'w') as f:
        f.write(content)
print('Done')

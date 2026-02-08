import subprocess
import sys
import os

# Install packages using the virtual environment Python
venv_python = os.path.join(os.getcwd(), '.venv', 'Scripts', 'python.exe')

print(f"Attempting to install packages using: {venv_python}")

# Install the packages
reqs = [
    'fastapi>=0.109.0',
    'uvicorn[standard]>=0.27.0',
    'pydantic>=2.5.0',
    'python-jose[cryptography]>=3.3.0',
    'passlib[bcrypt]>=1.7.4',
    'bcrypt>=4.0.0,<5.0.0',
    'email-validator>=2.1.0',
    'sqlmodel>=0.0.16',
    'python-multipart>=0.0.9',
    'python-dotenv>=1.0.0'
]

try:
    for req in reqs:
        result = subprocess.run([venv_python, '-m', 'pip', 'install', req],
                              capture_output=True, text=True)
        print(f"Installed {req}: {result.returncode == 0}")
        if result.returncode != 0:
            print(f"Error installing {req}: {result.stderr}")
except Exception as e:
    print(f"Error running installation: {e}")

print("Installation process completed.")
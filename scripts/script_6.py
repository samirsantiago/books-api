
# Criando arquivo de configuração para deploy no Render
render_yaml = '''services:
  - type: web
    name: books-api
    env: python
    region: oregon
    plan: free
    branch: main
    buildCommand: pip install -r requirements.txt
    startCommand: uvicorn api.main:app --host 0.0.0.0 --port $PORT
    envVars:
      - key: PYTHON_VERSION
        value: 3.11.0
'''

with open('render.yaml', 'w', encoding='utf-8') as f:
    f.write(render_yaml)

print("✅ render.yaml criado para deploy automático")

# Criando .gitignore
gitignore = '''# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual Environment
venv/
ENV/
env/

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# OS
.DS_Store
Thumbs.db

# Environment variables
.env
.env.local

# Logs
*.log

# Database
*.db
*.sqlite3

# CSV data (opcional - remover se quiser versionar os dados)
# data/*.csv
'''

with open('.gitignore', 'w', encoding='utf-8') as f:
    f.write(gitignore)

print("✅ .gitignore criado")

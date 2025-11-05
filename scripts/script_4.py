
# Criando arquivo requirements.txt
requirements = '''# Framework e servidor
fastapi==0.104.1
uvicorn[standard]==0.24.0
pydantic==2.5.0
pydantic-settings==2.1.0

# Web scraping
beautifulsoup4==4.12.2
requests==2.31.0
lxml==4.9.3

# Autenticação JWT
python-jose[cryptography]==3.3.0
passlib[bcrypt]==1.7.4
python-multipart==0.0.6

# Utilitários
python-dotenv==1.0.0
'''

with open('requirements.txt', 'w', encoding='utf-8') as f:
    f.write(requirements)

print("✅ requirements.txt criado")
print("\nDependências incluídas:")
print("- FastAPI + Uvicorn")
print("- BeautifulSoup4 + Requests")
print("- Python-Jose (JWT)")
print("- Passlib (hashing de senhas)")
print("- Pydantic")

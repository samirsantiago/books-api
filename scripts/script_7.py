
# Criando um guia passo a passo para execução do projeto
execution_guide = '''# 🚀 Guia de Execução Rápida - Books API

## Passo a Passo para Rodar o Projeto Localmente

### 1️⃣ Preparação do Ambiente

```bash
# Clone o repositório
git clone https://github.com/seu-usuario/books-api.git
cd books-api

# Crie e ative o ambiente virtual
python -m venv venv

# Linux/Mac
source venv/bin/activate

# Windows
venv\\Scripts\\activate

# Instale as dependências
pip install -r requirements.txt
```

### 2️⃣ Executar o Web Scraper

```bash
# Execute o scraper para coletar os dados
python scripts/scraper.py
```

**Saída esperada:**
```
🚀 Iniciando scraping de books.toscrape.com...
📄 Processando página 1...
📄 Processando página 2...
...
✅ Scraping completo! Total de páginas: 50
✅ 1000 livros salvos em data/books.csv
🎉 Scraping concluído com sucesso! Total de livros: 1000
```

**Tempo estimado:** 5-10 minutos

### 3️⃣ Iniciar a API

```bash
# Modo desenvolvimento (com auto-reload)
uvicorn api.main:app --reload

# Ou em modo produção
uvicorn api.main:app --host 0.0.0.0 --port 8000
```

**Saída esperada:**
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [xxxxx] using StatReload
INFO:     Started server process [xxxxx]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

### 4️⃣ Acessar a Documentação

Abra seu navegador e acesse:

- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc
- **API Root:** http://localhost:8000

### 5️⃣ Testar os Endpoints

#### Opção 1: Usando Swagger UI (Recomendado)

1. Acesse http://localhost:8000/docs
2. Clique em qualquer endpoint
3. Clique em "Try it out"
4. Preencha os parâmetros (se necessário)
5. Clique em "Execute"
6. Veja a resposta

#### Opção 2: Usando cURL

```bash
# Listar todos os livros
curl http://localhost:8000/api/v1/books | jq

# Buscar livro por ID
curl http://localhost:8000/api/v1/books/1 | jq

# Buscar por título
curl "http://localhost:8000/api/v1/books/search?title=light" | jq

# Listar categorias
curl http://localhost:8000/api/v1/categories | jq

# Estatísticas gerais
curl http://localhost:8000/api/v1/stats/overview | jq

# Health check
curl http://localhost:8000/api/v1/health | jq
```

#### Opção 3: Usando Python

```python
import requests
import json

# Base URL
BASE_URL = "http://localhost:8000/api/v1"

# 1. Listar todos os livros
response = requests.get(f"{BASE_URL}/books")
books = response.json()
print(f"Total de livros: {len(books)}")

# 2. Buscar livro específico
book = requests.get(f"{BASE_URL}/books/1").json()
print(f"Livro: {book['title']} - R$ {book['price']}")

# 3. Buscar por categoria
fiction_books = requests.get(
    f"{BASE_URL}/books/search",
    params={"category": "Fiction"}
).json()
print(f"Livros de ficção: {len(fiction_books)}")

# 4. Estatísticas
stats = requests.get(f"{BASE_URL}/stats/overview").json()
print(f"Preço médio: R$ {stats['average_price']}")

# 5. Top rated
top_books = requests.get(f"{BASE_URL}/books/top-rated").json()
print(f"Top 5 livros:")
for book in top_books[:5]:
    print(f"  - {book['title']} ({book['rating']} estrelas)")
```

### 6️⃣ Testar Autenticação JWT (Bônus)

#### Fazer Login

```bash
# Obter token
curl -X POST "http://localhost:8000/api/v1/auth/login" \\
  -H "Content-Type: application/x-www-form-urlencoded" \\
  -d "username=admin&password=admin123"
```

**Resposta:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

#### Usar Token para Acessar Rotas Protegidas

```bash
# Salve o token em uma variável
TOKEN="seu_token_aqui"

# Acesse informações do usuário
curl -X GET "http://localhost:8000/api/v1/users/me" \\
  -H "Authorization: Bearer $TOKEN"
```

---

## 🐛 Troubleshooting

### Problema: "Arquivo de dados não encontrado"

**Solução:** Execute o scraper primeiro:
```bash
python scripts/scraper.py
```

### Problema: "Port already in use"

**Solução:** Use uma porta diferente:
```bash
uvicorn api.main:app --port 8001
```

### Problema: "Module not found"

**Solução:** Certifique-se de que o ambiente virtual está ativado e as dependências instaladas:
```bash
pip install -r requirements.txt
```

### Problema: Scraper muito lento

**Solução:** O scraper tem delays intencionais para não sobrecarregar o servidor. Isso é uma boa prática de web scraping.

---

## 📊 Estrutura dos Dados

### Formato do CSV (data/books.csv)

```csv
id,title,price,rating,availability,category,description,image_url,book_url
1,"A Light in the Attic",51.77,3,"In stock","Poetry","...",https://...,https://...
```

### Campos:

- **id**: Identificador único do livro
- **title**: Título do livro
- **price**: Preço em libras (£)
- **rating**: Avaliação de 1 a 5 estrelas
- **availability**: Status de disponibilidade
- **category**: Categoria/gênero do livro
- **description**: Descrição do livro
- **image_url**: URL da capa do livro
- **book_url**: URL da página do livro

---

## 🔄 Atualizando os Dados

Para atualizar os dados dos livros:

```bash
# 1. Execute o scraper novamente
python scripts/scraper.py

# 2. Reinicie a API
# Pressione CTRL+C para parar
# Execute novamente:
uvicorn api.main:app --reload
```

---

## 📈 Monitoramento

### Verificar Saúde da API

```bash
curl http://localhost:8000/api/v1/health
```

**Resposta esperada:**
```json
{
  "status": "healthy",
  "message": "API operacional e dados acessíveis",
  "total_books": 1000
}
```

---

## 🎓 Dicas para o Tech Challenge

1. **Execute o scraper antes de iniciar a API**
2. **Teste todos os endpoints no Swagger UI**
3. **Documente quaisquer modificações no README**
4. **Grave um vídeo demonstrando a API funcionando**
5. **Faça deploy no Render e teste a URL pública**
6. **Inclua o badge do Google Cloud no README**

---

## ✅ Checklist de Entrega

- [ ] Repositório no GitHub criado e organizado
- [ ] README completo com todas as instruções
- [ ] Script de scraping funcional
- [ ] API com todos os endpoints obrigatórios
- [ ] Documentação Swagger funcionando
- [ ] Deploy realizado no Render
- [ ] Link público da API testado
- [ ] Vídeo de apresentação gravado (3-12 min)
- [ ] Diagrama arquitetural incluído
- [ ] Arquivo .txt com links submetido na plataforma

---

**Boa sorte com o Tech Challenge! 🚀**
'''

with open('EXECUTION_GUIDE.md', 'w', encoding='utf-8') as f:
    f.write(execution_guide)

print("✅ Guia de execução criado (EXECUTION_GUIDE.md)")
print("\nO guia inclui:")
print("- Passo a passo detalhado de instalação")
print("- Comandos para executar o scraper e API")
print("- Exemplos de teste com curl e Python")
print("- Troubleshooting de problemas comuns")
print("- Checklist de entrega do Tech Challenge")

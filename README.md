#  Books API - Tech Challenge Fase 1

API RESTful desenvolvida em FastAPI para consulta de livros, com dados extraídos via web scraping do site [books.toscrape.com](https://books.toscrape.com).

Desenvolvido por: Samir Santiago  
Curso: Pós-Tech FIAP - Machine Learning Engineering  
Fase: 1 - Tech Challenge

---

## Objetivo do Projeto

Desenvolver um pipeline completo de dados e uma API pública para servir informações sobre livros, pensando na escalabilidade e reusabilidade futura em modelos de machine learning.

---

## Arquitetura do Projeto

```
books-api/
├── scripts/
│   └── scraper.py          # Script de web scraping
├── api/
│   ├── __init__.py
│   ├── main.py             # Aplicação FastAPI principal
│   ├── models.py           # Modelos Pydantic
│   └── routes.py           # Rotas da API (opcional)
├── data/
│   └── books.csv           # Dados extraídos
├── requirements.txt        # Dependências do projeto
├── README.md              # Documentação
└── render.yaml            # Configuração para deploy no Render
```

### Pipeline de Dados

```
[Ingestão] → [Processamento] → [API] → [Consumo]
     ↓              ↓             ↓         ↓
  Scraper    Transformação   FastAPI   Cientistas
  (BS4)      CSV/Validação   (REST)    de Dados
```

---

## Instalação e Configuração

### Pré-requisitos

- Python 3.8+
- pip
- Git

### Passo 1: Clonar o Repositório


git clone https://github.com/seu-usuario/books-api.git
cd books-api
```

### Passo 2: Criar Ambiente Virtual


python -m venv venv

# Linux/Mac
source venv/bin/activate

# Windows
venv\Scripts\activate


### Passo 3: Instalar Dependências


pip install -r requirements.txt


### Passo 4: Executar o Web Scraper


python scripts/scraper.py


Este comando irá:
- Extrair dados de todos os livros do site books.toscrape.com
- Salvar os dados em `data/books.csv`
- Aproximadamente 1000 livros serão coletados

### Passo 5: Iniciar a API


# Desenvolvimento
uvicorn api.main:app --reload

# Produção
uvicorn api.main:app --host 0.0.0.0 --port 8000


A API estará disponível em: `http://localhost:8000`

---

## Documentação da API

### Documentação Interativa (Swagger)

Acesse: `http://localhost:8000/docs`

### Documentação Alternativa (ReDoc)

Acesse: `http://localhost:8000/redoc`

---

## Endpoints da API

### Endpoints Core (Obrigatórios)

#### 1. Listar Todos os Livros

GET /api/v1/books


**Resposta:**

[
  {
    "id": 1,
    "title": "A Light in the Attic",
    "price": 51.77,
    "rating": 3,
    "availability": "In stock",
    "category": "Poetry",
    "description": "It's hard to imagine...",
    "image_url": "https://books.toscrape.com/...",
    "book_url": "https://books.toscrape.com/..."
  }
]
```

#### 2. Buscar Livro por ID

GET /api/v1/books/{id}


**Exemplo:**

curl http://localhost:8000/api/v1/books/1


#### 3. Buscar Livros por Título e/ou Categoria

GET /api/v1/books/search?title={title}&category={category}


**Exemplos:**

# Buscar por título
curl "http://localhost:8000/api/v1/books/search?title=light"

# Buscar por categoria
curl "http://localhost:8000/api/v1/books/search?category=poetry"

# Buscar por ambos
curl "http://localhost:8000/api/v1/books/search?title=light&category=poetry"
```

#### 4. Listar Categorias

GET /api/v1/categories
```

**Resposta:**

{
  "categories": ["Poetry", "Fiction", "Mystery", ...],
  "total": 50
}


#### 5. Health Check

GET /api/v1/health


**Resposta:**

{
  "status": "healthy",
  "message": "API operacional e dados acessíveis",
  "total_books": 1000
}
```

---

### Endpoints de Insights (Opcionais)

#### 6. Estatísticas Gerais

GET /api/v1/stats/overview


**Resposta:**

{
  "total_books": 1000,
  "average_price": 35.20,
  "min_price": 10.00,
  "max_price": 59.99,
  "rating_distribution": {
    "1_stars": 50,
    "2_stars": 150,
    "3_stars": 300,
    "4_stars": 350,
    "5_stars": 150
  }
}


#### 7. Estatísticas por Categoria

GET /api/v1/stats/categories
```

#### 8. Livros Mais Bem Avaliados

GET /api/v1/books/top-rated


#### 9. Filtrar por Faixa de Preço

GET /api/v1/books/price-range?min=10&max=30


**Exemplo:**

curl "http://localhost:8000/api/v1/books/price-range?min=10&max=30"


---

### Endpoints de Autenticação (Bônus)

#### 10. Login

POST /api/v1/auth/login
Content-Type: application/x-www-form-urlencoded

username=admin&password=admin123


**Resposta:**

{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}


#### 11. Renovar Token

POST /api/v1/auth/refresh
Authorization: Bearer {token}


#### 12. Informações do Usuário

GET /api/v1/users/me
Authorization: Bearer {token}


---

## Deploy

### Deploy no Render

O projeto está configurado para deploy automático no Render.

**Link do deploy:** [https://seu-app.onrender.com](https://seu-app.onrender.com)

#### Configuração do Render:

1. Build Command:
  
   pip install -r requirements.txt
  

2. Start Command:
  
   uvicorn api.main:app --host 0.0.0.0 --port $PORT
 

3. Environment Variables:
   - `PYTHON_VERSION`: 3.11.0

---



## Testando a API

### Usando cURL


# Listar todos os livros
curl http://localhost:8000/api/v1/books

# Buscar livro específico
curl http://localhost:8000/api/v1/books/1

# Buscar por título
curl "http://localhost:8000/api/v1/books/search?title=light"

# Health check
curl http://localhost:8000/api/v1/health


### Usando Python


import requests

# Listar livros
response = requests.get("http://localhost:8000/api/v1/books")
books = response.json()
print(f"Total de livros: {len(books)}")

# Buscar por categoria
response = requests.get(
    "http://localhost:8000/api/v1/books/search",
    params={"category": "Fiction"}
)
fiction_books = response.json()
print(f"Livros de ficção: {len(fiction_books)}")


---

## Cenários de Uso para ML

Esta API foi projetada para facilitar o consumo por cientistas de dados e modelos de ML:

### 1. Sistema de Recomendação
- Utilizar dados de rating e categoria para treinar modelos de recomendação
- Endpoint: `/api/v1/books` fornece todos os dados necessários

### 2. Análise de Sentimento
- Usar descrições dos livros para análise de texto
- Endpoint: `/api/v1/books/{id}` contém descrições completas

### 3. Previsão de Preços
- Treinar modelos para prever preços com base em categoria e rating
- Endpoint: `/api/v1/stats/categories` fornece estatísticas agregadas

### 4. Clustering de Categorias
- Agrupar livros similares usando embeddings de título/descrição
- Endpoint: `/api/v1/categories` lista todas as categorias

---

## Diagrama Arquitetural



---

## Tecnologias Utilizadas

- FastAPI: Framework web para construção da API
- Uvicorn: Servidor ASGI de alta performance
- BeautifulSoup4: Biblioteca para web scraping
- Pydantic: Validação de dados e serialização
- Python-Jose: Implementação de JWT
- Passlib: Hashing de senhas
- Render: Plataforma de deploy

---

## Boas Práticas Implementadas

1. Documentação Automática: Swagger/OpenAPI integrado
2. Validação de Dados: Uso de Pydantic models
3. Tratamento de Erros: HTTPException com mensagens claras
4. Código Modular: Separação em scripts, models, e main
5. Type Hints: Tipagem estática em todo o código
6. CORS: Configurado para permitir acesso de diferentes origens
7. Autenticação JWT: Sistema de autenticação seguro (bônus)
8. Health Check: Endpoint para monitoramento da API
9. Logging: Mensagens informativas durante scraping
10. Rate Limiting: Delays no scraper para não sobrecarregar o servidor

---

## Próximos Passos e Melhorias

### Futuras Implementações:

1. Banco de Dados: Migrar de CSV para PostgreSQL/MongoDB
2. Cache: Implementar Redis para otimizar consultas
3. Paginação: Adicionar paginação aos endpoints
4. Filtros Avançados: Mais opções de busca e ordenação
5. Rate Limiting: Limitar requisições por IP
6. Testes: Implementar testes unitários e de integração
7. CI/CD: Pipeline automatizado com GitHub Actions
8. Monitoramento: Integrar com Prometheus/Grafana
9. Endpoints ML: Criar endpoints específicos para modelos ML
10. WebSocket: Suporte a atualizações em tempo real

---

## Autor

Nome: SAmir Silva Santiago
RM: rm369060 


---

## icença

Este projeto foi desenvolvido para fins educacionais como parte do Tech Challenge da Pós-Tech FIAP.



⭐ Se este projeto foi útil para você, considere dar uma estrela no repositório!

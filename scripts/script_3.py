
# Criando o arquivo principal da API com FastAPI
main_code = '''"""
API FastAPI para consulta de livros
Desenvolvido para o Tech Challenge - Fase 1 - Machine Learning Engineering
"""
from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from fastapi.responses import JSONResponse
from typing import List, Optional
import csv
from pathlib import Path
import statistics
from datetime import datetime, timedelta
from jose import JWTError, jwt
from passlib.context import CryptContext

from models import (
    Book, CategoryResponse, StatsOverview, CategoryStats, 
    HealthResponse, Token, User, UserInDB
)

# Configurações
SECRET_KEY = "09d25e094faa6ca2556c818166b7a9563b93f7099f6f0f4caa6cf63b88e8d3e7"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# Contexto de criptografia
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="api/v1/auth/login")

# Dados de usuários (simulado - em produção use banco de dados)
fake_users_db = {
    "admin": {
        "username": "admin",
        "full_name": "Admin User",
        "email": "admin@example.com",
        "hashed_password": pwd_context.hash("admin123"),
        "disabled": False,
    }
}

# Inicializar FastAPI
app = FastAPI(
    title="Books API",
    description="API pública para consulta de livros extraídos de books.toscrape.com",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Caminho do arquivo de dados
DATA_FILE = Path(__file__).parent.parent / "data" / "books.csv"

# Carregar dados dos livros
def load_books() -> List[dict]:
    """Carrega os dados dos livros do arquivo CSV"""
    books = []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                books.append({
                    "id": int(row["id"]),
                    "title": row["title"],
                    "price": float(row["price"]),
                    "rating": int(row["rating"]),
                    "availability": row["availability"],
                    "category": row["category"],
                    "description": row.get("description", ""),
                    "image_url": row.get("image_url", ""),
                    "book_url": row.get("book_url", "")
                })
    except FileNotFoundError:
        raise HTTPException(
            status_code=500,
            detail="Arquivo de dados não encontrado. Execute o scraper primeiro."
        )
    return books

# Funções de autenticação
def verify_password(plain_password, hashed_password):
    """Verifica se a senha está correta"""
    return pwd_context.verify(plain_password, hashed_password)

def get_user(username: str):
    """Busca usuário no banco de dados"""
    if username in fake_users_db:
        user_dict = fake_users_db[username]
        return UserInDB(**user_dict)

def authenticate_user(username: str, password: str):
    """Autentica usuário"""
    user = get_user(username)
    if not user:
        return False
    if not verify_password(password, user.hashed_password):
        return False
    return user

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    """Cria token JWT"""
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

async def get_current_user(token: str = Depends(oauth2_scheme)):
    """Obtém o usuário atual a partir do token"""
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Não foi possível validar as credenciais",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    user = get_user(username)
    if user is None:
        raise credentials_exception
    return user

# Rotas da API

@app.get("/", tags=["Root"])
async def root():
    """Endpoint raiz"""
    return {
        "message": "Books API - Tech Challenge Fase 1",
        "version": "1.0.0",
        "documentation": "/docs",
        "alternative_docs": "/redoc"
    }

# Endpoints Core

@app.get("/api/v1/books", response_model=List[Book], tags=["Books"])
async def get_all_books():
    """Lista todos os livros disponíveis na base de dados"""
    books = load_books()
    return books

@app.get("/api/v1/books/{book_id}", response_model=Book, tags=["Books"])
async def get_book_by_id(book_id: int):
    """Retorna detalhes completos de um livro específico pelo ID"""
    books = load_books()
    book = next((b for b in books if b["id"] == book_id), None)
    if not book:
        raise HTTPException(status_code=404, detail="Livro não encontrado")
    return book

@app.get("/api/v1/books/search", response_model=List[Book], tags=["Books"])
async def search_books(title: Optional[str] = None, category: Optional[str] = None):
    """Busca livros por título e/ou categoria"""
    books = load_books()
    
    if title:
        books = [b for b in books if title.lower() in b["title"].lower()]
    
    if category:
        books = [b for b in books if category.lower() in b["category"].lower()]
    
    return books

@app.get("/api/v1/categories", response_model=CategoryResponse, tags=["Categories"])
async def get_categories():
    """Lista todas as categorias de livros disponíveis"""
    books = load_books()
    categories = sorted(list(set(b["category"] for b in books)))
    return CategoryResponse(categories=categories, total=len(categories))

@app.get("/api/v1/health", response_model=HealthResponse, tags=["Health"])
async def health_check():
    """Verifica status da API e conectividade com os dados"""
    try:
        books = load_books()
        return HealthResponse(
            status="healthy",
            message="API operacional e dados acessíveis",
            total_books=len(books)
        )
    except Exception as e:
        return HealthResponse(
            status="unhealthy",
            message=f"Erro ao acessar dados: {str(e)}",
            total_books=0
        )

# Endpoints de Insights

@app.get("/api/v1/stats/overview", response_model=StatsOverview, tags=["Statistics"])
async def get_stats_overview():
    """Estatísticas gerais da coleção"""
    books = load_books()
    prices = [b["price"] for b in books]
    ratings = [b["rating"] for b in books]
    
    rating_dist = {}
    for r in range(1, 6):
        rating_dist[f"{r}_stars"] = len([b for b in books if b["rating"] == r])
    
    return StatsOverview(
        total_books=len(books),
        average_price=round(statistics.mean(prices), 2),
        min_price=min(prices),
        max_price=max(prices),
        rating_distribution=rating_dist
    )

@app.get("/api/v1/stats/categories", response_model=List[CategoryStats], tags=["Statistics"])
async def get_category_stats():
    """Estatísticas detalhadas por categoria"""
    books = load_books()
    categories = set(b["category"] for b in books)
    
    stats = []
    for cat in categories:
        cat_books = [b for b in books if b["category"] == cat]
        prices = [b["price"] for b in cat_books]
        
        stats.append(CategoryStats(
            category=cat,
            total_books=len(cat_books),
            average_price=round(statistics.mean(prices), 2),
            min_price=min(prices),
            max_price=max(prices)
        ))
    
    return sorted(stats, key=lambda x: x.total_books, reverse=True)

@app.get("/api/v1/books/top-rated", response_model=List[Book], tags=["Books"])
async def get_top_rated_books():
    """Lista os livros com melhor avaliação (rating mais alto)"""
    books = load_books()
    top_books = sorted(books, key=lambda x: x["rating"], reverse=True)
    return top_books[:20]

@app.get("/api/v1/books/price-range", response_model=List[Book], tags=["Books"])
async def get_books_by_price_range(min_price: float = 0, max_price: float = 1000):
    """Filtra livros dentro de uma faixa de preço específica"""
    books = load_books()
    filtered = [b for b in books if min_price <= b["price"] <= max_price]
    return filtered

# Endpoints de Autenticação (Bônus)

@app.post("/api/v1/auth/login", response_model=Token, tags=["Authentication"])
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    """Obter token de acesso"""
    user = authenticate_user(form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Usuário ou senha incorretos",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}

@app.post("/api/v1/auth/refresh", response_model=Token, tags=["Authentication"])
async def refresh_token(current_user: User = Depends(get_current_user)):
    """Renovar token de acesso"""
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": current_user.username}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}

@app.get("/api/v1/users/me", response_model=User, tags=["Authentication"])
async def read_users_me(current_user: User = Depends(get_current_user)):
    """Obter informações do usuário atual"""
    return current_user

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
'''

with open('main.py', 'w', encoding='utf-8') as f:
    f.write(main_code)

print("✅ API FastAPI criada (main.py)")
print("\nEndpoints implementados:")
print("📌 Core:")
print("  - GET /api/v1/books")
print("  - GET /api/v1/books/{id}")
print("  - GET /api/v1/books/search")
print("  - GET /api/v1/categories")
print("  - GET /api/v1/health")
print("\n📊 Insights:")
print("  - GET /api/v1/stats/overview")
print("  - GET /api/v1/stats/categories")
print("  - GET /api/v1/books/top-rated")
print("  - GET /api/v1/books/price-range")
print("\n🔐 Autenticação (Bônus):")
print("  - POST /api/v1/auth/login")
print("  - POST /api/v1/auth/refresh")
print("  - GET /api/v1/users/me")

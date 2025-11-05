
# Criando os modelos Pydantic
models_code = '''"""
Modelos Pydantic para validação e serialização de dados
"""
from pydantic import BaseModel, Field
from typing import Optional, List

class BookBase(BaseModel):
    """Modelo base para um livro"""
    title: str = Field(..., description="Título do livro")
    price: float = Field(..., ge=0, description="Preço do livro em libras")
    rating: int = Field(..., ge=1, le=5, description="Avaliação do livro (1-5)")
    availability: str = Field(..., description="Status de disponibilidade")
    category: str = Field(..., description="Categoria do livro")
    description: Optional[str] = Field(None, description="Descrição do livro")
    image_url: Optional[str] = Field(None, description="URL da imagem do livro")
    book_url: Optional[str] = Field(None, description="URL da página do livro")

class Book(BookBase):
    """Modelo completo de um livro com ID"""
    id: int = Field(..., description="ID único do livro")
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": 1,
                "title": "A Light in the Attic",
                "price": 51.77,
                "rating": 3,
                "availability": "In stock",
                "category": "Poetry",
                "description": "It's hard to imagine a world without A Light in the Attic...",
                "image_url": "https://books.toscrape.com/media/cache/2c/da/2cdad67c44b002e7ead0cc35693c0e8b.jpg",
                "book_url": "https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html"
            }
        }

class BookSearch(BaseModel):
    """Modelo para parâmetros de busca"""
    title: Optional[str] = Field(None, description="Buscar por título")
    category: Optional[str] = Field(None, description="Buscar por categoria")

class CategoryResponse(BaseModel):
    """Modelo de resposta para categorias"""
    categories: List[str]
    total: int

class StatsOverview(BaseModel):
    """Estatísticas gerais da coleção"""
    total_books: int
    average_price: float
    min_price: float
    max_price: float
    rating_distribution: dict
    
class CategoryStats(BaseModel):
    """Estatísticas por categoria"""
    category: str
    total_books: int
    average_price: float
    min_price: float
    max_price: float

class HealthResponse(BaseModel):
    """Resposta do health check"""
    status: str
    message: str
    total_books: int

class TokenData(BaseModel):
    """Dados do token JWT"""
    username: Optional[str] = None

class User(BaseModel):
    """Modelo de usuário"""
    username: str
    email: Optional[str] = None
    full_name: Optional[str] = None
    disabled: Optional[bool] = None

class UserInDB(User):
    """Usuário no banco de dados"""
    hashed_password: str

class Token(BaseModel):
    """Token de acesso"""
    access_token: str
    token_type: str
'''

with open('models.py', 'w', encoding='utf-8') as f:
    f.write(models_code)

print("✅ Modelos Pydantic criados (models.py)")
print("Modelos incluídos:")
print("- Book, BookBase, BookSearch")
print("- CategoryResponse, StatsOverview, CategoryStats")
print("- HealthResponse, Token, User, UserInDB")

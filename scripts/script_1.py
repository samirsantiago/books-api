
# Criando o código do web scraper
scraper_code = '''"""
Script de Web Scraping para extrair dados de livros do site books.toscrape.com
"""
import requests
from bs4 import BeautifulSoup
import csv
import time
from pathlib import Path

# Configuração
BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"
OUTPUT_FILE = Path(__file__).parent.parent / "data" / "books.csv"

def get_rating_number(rating_class):
    """Converte a classe de rating em número"""
    ratings = {
        "One": 1,
        "Two": 2,
        "Three": 3,
        "Four": 4,
        "Five": 5
    }
    return ratings.get(rating_class, 0)

def scrape_book_details(book_url):
    """Extrai detalhes adicionais de uma página de livro específica"""
    try:
        response = requests.get(book_url, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.content, "html.parser")
        
        # Extrair categoria
        breadcrumb = soup.select("ul.breadcrumb li")
        category = breadcrumb[2].text.strip() if len(breadcrumb) > 2 else "Unknown"
        
        # Extrair descrição
        product_description = soup.select_one("#product_description + p")
        description = product_description.text.strip() if product_description else ""
        
        # Extrair URL da imagem
        image_tag = soup.select_one("div.item.active img")
        image_url = f"https://books.toscrape.com/{image_tag['src'].replace('../', '')}" if image_tag else ""
        
        return category, description, image_url
    except Exception as e:
        print(f"Erro ao extrair detalhes do livro: {e}")
        return "Unknown", "", ""

def scrape_books():
    """Função principal para fazer scraping de todos os livros"""
    books_data = []
    page = 1
    book_id = 1
    
    print("🚀 Iniciando scraping de books.toscrape.com...")
    
    while True:
        url = BASE_URL.format(page)
        print(f"📄 Processando página {page}...")
        
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
        except requests.exceptions.RequestException as e:
            print(f"✅ Scraping completo! Total de páginas: {page - 1}")
            break
        
        soup = BeautifulSoup(response.content, "html.parser")
        books = soup.select("article.product_pod")
        
        if not books:
            break
        
        for book in books:
            # Título
            title_tag = book.select_one("h3 a")
            title = title_tag["title"] if title_tag else "Unknown"
            
            # Preço
            price_tag = book.select_one("p.price_color")
            price = price_tag.text.strip().replace("£", "") if price_tag else "0.00"
            
            # Rating
            rating_tag = book.select_one("p.star-rating")
            rating_class = rating_tag["class"][1] if rating_tag and len(rating_tag["class"]) > 1 else "Zero"
            rating = get_rating_number(rating_class)
            
            # Disponibilidade
            availability_tag = book.select_one("p.instock.availability")
            availability = availability_tag.text.strip() if availability_tag else "Out of stock"
            
            # URL do livro para detalhes
            book_link = book.select_one("h3 a")
            book_url = f"https://books.toscrape.com/catalogue/{book_link['href']}" if book_link else ""
            
            # Extrair detalhes adicionais
            category, description, image_url = scrape_book_details(book_url)
            
            # Adicionar dados do livro
            books_data.append({
                "id": book_id,
                "title": title,
                "price": float(price),
                "rating": rating,
                "availability": availability,
                "category": category,
                "description": description,
                "image_url": image_url,
                "book_url": book_url
            })
            
            book_id += 1
            time.sleep(0.1)  # Delay para não sobrecarregar o servidor
        
        page += 1
        time.sleep(0.5)  # Delay entre páginas
    
    # Salvar em CSV
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    
    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as csvfile:
        fieldnames = ["id", "title", "price", "rating", "availability", "category", "description", "image_url", "book_url"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        writer.writeheader()
        writer.writerows(books_data)
    
    print(f"✅ {len(books_data)} livros salvos em {OUTPUT_FILE}")
    return len(books_data)

if __name__ == "__main__":
    total = scrape_books()
    print(f"\\n🎉 Scraping concluído com sucesso! Total de livros: {total}")
'''

# Salvando o arquivo do scraper
with open('scraper.py', 'w', encoding='utf-8') as f:
    f.write(scraper_code)

print("✅ Script de web scraping criado (scraper.py)")
print("Características:")
print("- Extrai todos os livros de books.toscrape.com")
print("- Captura: título, preço, rating, disponibilidade, categoria, descrição, URL da imagem")
print("- Salva os dados em CSV")
print("- Implementa delays para não sobrecarregar o servidor")

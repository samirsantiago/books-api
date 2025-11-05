
# Criando documento com orientações para o vídeo de apresentação
video_guide = '''# 🎥 Roteiro para Vídeo de Apresentação - Tech Challenge

## ⏱️ Duração: 3-12 minutos

---

## 📋 Estrutura Sugerida

### 1. Introdução (30 segundos)

**O que falar:**
- "Olá, meu nome é [Seu Nome], RM [Seu RM]"
- "Este é o projeto do Tech Challenge Fase 1 da Pós-Tech FIAP"
- "Vou apresentar a Books API, uma API RESTful para consulta de livros"

**O que mostrar:**
- Tela inicial do GitHub com o repositório
- README.md visível

---

### 2. Visão Geral do Projeto (1-2 minutos)

**O que falar:**
- "O objetivo é criar um pipeline completo de dados"
- "Extraímos dados de books.toscrape.com via web scraping"
- "Processamos e disponibilizamos via API REST"
- "Pensado para uso em projetos de Machine Learning"

**O que mostrar:**
- Diagrama arquitetural
- Estrutura de pastas do projeto
- Arquivo requirements.txt

---

### 3. Demonstração do Web Scraping (1-2 minutos)

**O que falar:**
- "Primeiro, executamos o script de web scraping"
- "Ele coleta dados de aproximadamente 1000 livros"
- "Captura: título, preço, rating, categoria, descrição, imagem"
- "Os dados são salvos em formato CSV"

**O que mostrar:**
- Terminal executando: `python scripts/scraper.py`
- Saída do scraping (mensagens de progresso)
- Arquivo CSV gerado em data/books.csv
- Abrir o CSV no editor (mostrar algumas linhas)

**Comandos:**
```bash
cd books-api
source venv/bin/activate  # ou venv\\Scripts\\activate no Windows
python scripts/scraper.py
```

---

### 4. Demonstração da API Local (2-3 minutos)

**O que falar:**
- "Agora vamos iniciar a API localmente"
- "A API usa FastAPI, um framework moderno e de alta performance"
- "Possui documentação automática via Swagger"

**O que mostrar:**
- Terminal iniciando API: `uvicorn api.main:app --reload`
- Navegador acessando http://localhost:8000/docs
- Interface Swagger UI

**Teste alguns endpoints:**

1. **GET /api/v1/health**
   - Clique em "Try it out" → "Execute"
   - Mostre a resposta JSON

2. **GET /api/v1/books**
   - Execute e mostre a lista de livros
   - Destaque a estrutura dos dados

3. **GET /api/v1/books/1**
   - Busque um livro específico
   - Mostre os detalhes completos

4. **GET /api/v1/books/search**
   - Adicione parâmetro title: "light"
   - Execute e mostre os resultados

5. **GET /api/v1/stats/overview**
   - Mostre as estatísticas gerais
   - Comente sobre os insights

---

### 5. Demonstração da API em Produção (2-3 minutos)

**O que falar:**
- "A API está deployada no Render"
- "Vou demonstrar chamadas reais à API em produção"
- "Qualquer pessoa pode consumir esses dados"

**O que mostrar:**
- Navegador acessando: https://seu-app.onrender.com/docs
- Teste os mesmos endpoints em produção
- Mostre que funciona igual ao local

**Alternativa usando cURL no terminal:**
```bash
# Listar livros
curl https://seu-app.onrender.com/api/v1/books | jq

# Buscar por categoria
curl "https://seu-app.onrender.com/api/v1/books/search?category=Fiction" | jq

# Estatísticas
curl https://seu-app.onrender.com/api/v1/stats/overview | jq
```

---

### 6. Arquitetura e Pipeline (1-2 minutos)

**O que falar:**
- "O pipeline segue o fluxo: Ingestão → Processamento → API → Consumo"
- "Foi projetado pensando em escalabilidade"
- "Pode ser facilmente integrado com modelos de ML"

**O que mostrar:**
- Diagrama arquitetural
- Explique cada componente:
  1. Web Scraper (BeautifulSoup)
  2. CSV Storage
  3. FastAPI Backend
  4. Consumidores (Data Scientists, ML Models, Apps)

---

### 7. Boas Práticas Implementadas (1 minuto)

**O que falar:**
- "Algumas boas práticas que implementei:"

**Liste rapidamente:**
1. ✅ Documentação automática (Swagger/OpenAPI)
2. ✅ Validação de dados com Pydantic
3. ✅ Type hints em todo o código
4. ✅ Tratamento de erros com HTTPException
5. ✅ Código modular e organizado
6. ✅ Autenticação JWT (bônus)
7. ✅ Health check endpoint
8. ✅ CORS configurado
9. ✅ README completo
10. ✅ Deploy automatizado

**O que mostrar:**
- Código do main.py (rapidamente)
- Models.py com Pydantic
- Arquivo README

---

### 8. Funcionalidades Bônus (30 segundos - opcional)

**O que falar:**
- "Implementei funcionalidades extras como desafio bônus"

**O que mostrar:**
- Autenticação JWT
  - POST /api/v1/auth/login
  - Mostre o token gerado
- Endpoints de ML-ready (se implementou)

---

### 9. Cenários de Uso para ML (1 minuto)

**O que falar:**
- "Esta API foi projetada pensando em casos de uso de ML"

**Exemplos:**
1. **Sistema de Recomendação**
   - Usar ratings e categorias
   
2. **Análise de Sentimento**
   - Processar descrições dos livros
   
3. **Previsão de Preços**
   - Treinar modelos baseados em categoria e rating
   
4. **Clustering**
   - Agrupar livros similares

**O que mostrar:**
- Endpoint /api/v1/books retornando dados estruturados
- Endpoint /api/v1/stats/categories com agregações

---

### 10. Conclusão (30 segundos)

**O que falar:**
- "Resumindo, desenvolvi um pipeline completo"
- "Web scraping → Processamento → API → Consumo"
- "Pronto para ser usado em projetos de ML"
- "Código disponível no GitHub"
- "API pública no Render"
- "Obrigado!"

**O que mostrar:**
- Tela final mostrando:
  - Link do GitHub
  - Link da API em produção
  - Seu contato/LinkedIn

---

## 🎬 Dicas de Gravação

### Preparação:

1. **Teste tudo antes de gravar**
   - API local funcionando
   - API em produção funcionando
   - Todos os comandos testados

2. **Organize as janelas**
   - Terminal à esquerda
   - Navegador à direita
   - Editor de código (se necessário)

3. **Use zoom**
   - Fonte grande no terminal (16-18pt)
   - Zoom no navegador (125-150%)

### Durante a gravação:

1. **Fale claramente e pausadamente**
2. **Não se preocupe com pequenas pausas**
3. **Se errar, pode recomeçar**
4. **Mantenha o ritmo constante**
5. **Não se prolongue além de 12 minutos**

### Ferramentas de gravação:

- **Loom** (recomendado): loom.com
- **OBS Studio**: obsproject.com
- **Zoom**: grave uma reunião sozinho
- **ShareX**: Windows
- **QuickTime**: macOS

### Após gravar:

1. **Assista o vídeo completo**
2. **Verifique áudio e vídeo**
3. **Confirme que todos os endpoints foram mostrados**
4. **Faça upload no YouTube (não listado) ou Google Drive**
5. **Copie o link e adicione no README**

---

## ✅ Checklist do Vídeo

Antes de finalizar, confirme que você mostrou:

- [ ] Seu nome e RM
- [ ] Repositório GitHub
- [ ] Script de web scraping em execução
- [ ] Arquivo CSV gerado
- [ ] API local rodando
- [ ] Documentação Swagger
- [ ] Pelo menos 5 endpoints testados
- [ ] API em produção (Render)
- [ ] Diagrama arquitetural
- [ ] Boas práticas implementadas
- [ ] Código organizado
- [ ] README completo

---

## 📝 Exemplo de Script Completo

**[00:00]** "Olá, meu nome é João Silva, RM 12345. Este é meu projeto do Tech Challenge Fase 1."

**[00:10]** "Desenvolvi uma API REST para consulta de livros, com dados extraídos via web scraping."

**[00:20]** "Vamos ver a arquitetura do projeto..." [mostre diagrama]

**[00:40]** "Primeiro, executamos o web scraper..." [execute script]

**[01:40]** "Agora vamos iniciar a API..." [inicie uvicorn]

**[02:00]** "Aqui está a documentação Swagger..." [mostre /docs]

**[02:20]** "Vou testar alguns endpoints..." [teste 5-6 endpoints]

**[04:20]** "A API também está em produção no Render..." [mostre URL pública]

**[05:20]** "Implementei boas práticas como..." [liste rapidamente]

**[06:00]** "Esta API pode ser usada para..." [cenários de ML]

**[06:40]** "Obrigado! Links no README do GitHub."

---

## 🌟 Dica Final

**Mostre entusiasmo!** Este é um projeto completo que você desenvolveu. Demonstre orgulho do seu trabalho e confiança no que está apresentando.

**Boa sorte! 🚀**
'''

with open('VIDEO_GUIDE.md', 'w', encoding='utf-8') as f:
    f.write(video_guide)

print("✅ Roteiro para vídeo criado (VIDEO_GUIDE.md)")
print("\nConteúdo:")
print("- Estrutura detalhada para vídeo de 3-12 min")
print("- O que falar e mostrar em cada seção")
print("- Comandos para demonstração")
print("- Dicas de gravação")
print("- Checklist de verificação")
print("- Script exemplo com timestamps")

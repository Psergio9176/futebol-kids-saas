# Futebol Kids SaaS

Plataforma SaaS para gestão de escolas de futebol infantil.

## Stack Tecnológica

### Backend
- Python 3.13
- FastAPI
- SQLAlchemy 2.0 (Async)
- Alembic
- PostgreSQL 16
- Pydantic V2
- JWT Authentication
- MinIO (S3-compatible)

### Frontend
- React 18
- TypeScript
- Vite
- TailwindCSS
- Shadcn UI
- React Query
- React Hook Form + Zod
- React Router DOM

### Infraestrutura
- Docker + Docker Compose
- PostgreSQL
- MinIO

## Pré-requisitos

- Docker + Docker Compose
- Node.js 20+ (desenvolvimento local)
- Python 3.13+ (desenvolvimento local)

## Instalação

### Com Docker (Recomendado)

```bash
# Clonar o repositório
git clone <repository-url>
cd futebol-kids

# Copiar variáveis de ambiente
cp .env.example .env

# Subir todos os serviços
docker compose up -d

# Acessar:
# Frontend: http://localhost:5173
# Backend: http://localhost:8000
# API Docs: http://localhost:8000/api/docs
# MinIO Console: http://localhost:9001
```

### Desenvolvimento Local

```bash
# Backend
cd backend
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
pip install -r requirements.txt
alembic upgrade head
uvicorn app.main:app --reload

# Frontend
cd frontend
npm install
npm run dev
```

## Credenciais Padrão (Seed)

| Email | Senha | Perfil |
|-------|-------|--------|
| admin@escolafc.com.br | admin123 | Administrador |
| secretaria@escolafc.com.br | secretaria123 | Secretária |

## Estrutura do Projeto

```
futebol-kids/
├── backend/
│   ├── app/
│   │   ├── api/           # Rotas da API
│   │   ├── core/          # Configurações, segurança, dependências
│   │   ├── database/      # Sessão, migrations, seeds
│   │   ├── models/        # Modelos SQLAlchemy
│   │   ├── schemas/       # Schemas Pydantic (DTOs)
│   │   ├── services/      # Lógica de negócio
│   │   ├── repositories/  # Acesso a dados
│   │   ├── middlewares/   # Middlewares
│   │   └── utils/         # Utilitários (S3, etc)
│   ├── alembic/           # Migrations
│   ├── scripts/           # Scripts SQL
│   ├── docs/              # Documentação
│   └── tests/             # Testes
├── frontend/
│   └── src/
│       ├── components/    # Componentes React
│       ├── pages/         # Páginas
│       ├── layouts/       # Layouts
│       ├── hooks/         # Hooks customizados
│       ├── services/      # Serviços API
│       ├── contexts/      # Contexts React
│       ├── types/         # Tipos TypeScript
│       └── routes/        # Rotas
├── docker-compose.yml
├── .env.example
└── README.md
```

## Funcionalidades

- [x] Autenticação JWT (Login, Logout, Refresh Token)
- [x] Multi-Tenant (isolamento por escola)
- [x] Dashboard com métricas
- [x] CRUD de Alunos com busca, filtros e paginação
- [x] CRUD de Professores
- [x] CRUD de Categorias (Sub-5 a Sub-15)
- [x] CRUD de Turmas com controle de ocupação
- [x] Controle de Presença
- [x] Financeiro (mensalidades, inadimplência)
- [x] Upload de documentos (MinIO/S3)
- [x] Dark Mode
- [x] Layout responsivo

## API

A documentação da API está disponível em:
- Swagger: http://localhost:8000/api/docs
- ReDoc: http://localhost:8000/api/redoc

### Endpoints Principais

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| POST | /api/v1/auth/login | Login |
| POST | /api/v1/auth/refresh | Refresh Token |
| GET | /api/v1/dashboard | Dashboard |
| GET | /api/v1/students | Listar alunos |
| POST | /api/v1/students | Criar aluno |
| GET | /api/v1/teachers | Listar professores |
| GET | /api/v1/categories | Listar categorias |
| GET | /api/v1/classes | Listar turmas |
| GET | /api/v1/financial | Listar financeiro |
| GET | /api/v1/financial/dashboard | Dashboard financeiro |

## Deploy

### Railway (MVP)

1. Criar conta no Railway
2. Conectar repositório GitHub
3. Adicionar variáveis de ambiente
4. Deploy automático

### AWS (Produção)

1. ECS Fargate para backend
2. RDS para PostgreSQL
3. S3 para uploads
4. CloudFront para frontend

## Licença

MIT

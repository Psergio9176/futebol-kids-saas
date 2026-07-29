# Diagrama Entidade-Relacionamento (DER)

## Visão Geral

O sistema utiliza um modelo relacional com PostgreSQL, seguindo o padrão Multi-Tenant onde todas as tabelas possuem relacionamento com a tabela `schools`.

## Tabelas e Relacionamentos

```
┌─────────────────────┐
│       schools        │
├─────────────────────┤
│ id (PK)             │
│ name                │
│ cnpj                │
│ phone               │
│ email               │
│ address             │
│ logo_url            │
│ is_active           │
│ created_at          │
│ updated_at          │
└─────────┬───────────┘
          │
          │ 1:N
          │
┌─────────┴───────────────────────────────────────────────────┐
│                                                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │    users      │  │  categories  │  │   teachers   │      │
│  ├──────────────┤  ├──────────────┤  ├──────────────┤      │
│  │ id (PK)      │  │ id (PK)      │  │ id (PK)      │      │
│  │ school_id(FK)│  │ school_id(FK)│  │ school_id(FK)│      │
│  │ email        │  │ name         │  │ full_name    │      │
│  │ hashed_pwd   │  │ description  │  │ cpf          │      │
│  │ full_name    │  │ min_age      │  │ email        │      │
│  │ role         │  │ max_age      │  │ phone        │      │
│  │ is_active    │  │ is_active    │  │ specialty    │      │
│  └──────────────┘  └──────┬───────┘  │ categories   │      │
│                           │          │ is_active    │      │
│                           │          └──────┬───────┘      │
│                           │                 │               │
│                           │    ┌────────────┘               │
│                           │    │                            │
│                           │    │ 1:N                        │
│                           │    │                            │
│  ┌────────────────────────┴────┴──────────────────────┐    │
│  │                    classes                          │    │
│  ├────────────────────────────────────────────────────┤    │
│  │ id (PK)                                            │    │
│  │ school_id (FK)                                     │    │
│  │ category_id (FK) ──► categories                    │    │
│  │ teacher_id (FK) ──► teachers                       │    │
│  │ name                                               │    │
│  │ days                                               │    │
│  │ schedule                                           │    │
│  │ max_students                                       │    │
│  │ is_active                                          │    │
│  └────────────────────────┬───────────────────────────┘    │
│                           │                                 │
│                           │ 1:N                             │
│                           │                                 │
│  ┌────────────────────────┴───────────────────────────┐    │
│  │                    students                         │    │
│  ├────────────────────────────────────────────────────┤    │
│  │ id (PK)                                            │    │
│  │ school_id (FK)                                     │    │
│  │ category_id (FK) ──► categories                    │    │
│  │ teacher_id (FK) ──► teachers                       │    │
│  │ class_id (FK) ──► classes                          │    │
│  │ full_name                                          │    │
│  │ photo_url                                          │    │
│  │ birth_date                                         │    │
│  │ gender                                             │    │
│  │ cpf / rg                                           │    │
│  │ guardian_name / guardian_cpf                        │    │
│  │ phone / whatsapp / email                           │    │
│  │ address                                            │    │
│  │ enrollment_date                                    │    │
│  │ status                                             │    │
│  │ observations                                       │    │
│  │ medical_certificate_url                            │    │
│  │ is_active                                          │    │
│  └───────┬──────────────┬──────────────┬─────────────┘    │
│          │              │              │                    │
│          │ 1:N          │ 1:N          │ 1:N               │
│          │              │              │                    │
│  ┌───────┴──────┐ ┌─────┴─────┐ ┌─────┴──────┐           │
│  │ attendances  │ │financials │ │ documents  │           │
│  ├──────────────┤ ├───────────┤ ├────────────┤           │
│  │ id (PK)      │ │ id (PK)   │ │ id (PK)    │           │
│  │ school_id(FK)│ │school_id  │ │ school_id  │           │
│  │ student_id   │ │student_id │ │ student_id │           │
│  │ class_id(FK) │ │ amount    │ │ doc_type   │           │
│  │ date         │ │ due_date  │ │ file_name  │           │
│  │ status       │ │pay_date   │ │ file_url   │           │
│  │ justification│ │ status    │ │ file_size  │           │
│  └──────────────┘ └───────────┘ └────────────┘           │
│                                                            │
└────────────────────────────────────────────────────────────┘
```

## Chaves Estrangeiras

| Tabela | Coluna | Referencia |
|--------|--------|------------|
| users | school_id | schools.id |
| categories | school_id | schools.id |
| teachers | school_id | schools.id |
| classes | school_id | schools.id |
| classes | category_id | categories.id |
| classes | teacher_id | teachers.id |
| students | school_id | schools.id |
| students | category_id | categories.id |
| students | teacher_id | teachers.id |
| students | class_id | classes.id |
| attendances | school_id | schools.id |
| attendances | student_id | students.id |
| attendances | class_id | classes.id |
| financials | school_id | schools.id |
| financials | student_id | students.id |
| documents | school_id | schools.id |
| documents | student_id | students.id |

## Índices

- `idx_users_school_id` - Busca de usuários por escola
- `idx_users_email` - Login por email
- `idx_students_school_id` - Listagem de alunos por escola
- `idx_students_category_id` - Filtro por categoria
- `idx_students_teacher_id` - Filtro por professor
- `idx_students_class_id` - Filtro por turma
- `idx_students_full_name` - Busca por nome
- `idx_attendances_class_date` - Consulta de presença por turma e data
- `idx_financials_status` - Filtro por situação financeira
- `idx_financials_due_date` - Consulta de vencimentos

## Regras de Multi-Tenant

1. Todas as tabelas possuem `school_id` como coluna de isolamento
2. Queries sempre filtram por `school_id` do usuário logado
3. foreign keys com `ON DELETE CASCADE` garantem exclusão em cascata
4. Nenhuma escola pode visualizar dados de outra

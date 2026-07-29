-- ============================================
-- SEED DATA - FUTEBOL KIDS SAAS
-- ============================================

-- Escola padrão
INSERT INTO schools (id, name, cnpj, phone, email, address)
VALUES (
    'a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11',
    'Escola de Futebol FC',
    '12.345.678/0001-90',
    '(11) 99999-9999',
    'contato@escolafc.com.br',
    'Rua do Futebol, 123'
);

-- Usuários
INSERT INTO users (id, school_id, email, hashed_password, full_name, role)
VALUES
    ('b0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'admin@escolafc.com.br', '$2b$12$LJ3m4ys3Lk0TSwHjnF4R4.K4Y7W1dK1pH1qN2vR3bC4dE5fG6hI7', 'Administrador', 'admin'),
    ('c0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'secretaria@escolafc.com.br', '$2b$12$LJ3m4ys3Lk0TSwHjnF4R4.K4Y7W1dK1pH1qN2vR3bC4dE5fG6hI7', 'Maria Secretaria', 'secretary');

-- Categorias
INSERT INTO categories (id, school_id, name, description, min_age, max_age)
VALUES
    ('d0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'Sub-5', 'Categoria Sub-5 anos', '3', '5'),
    ('e0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'Sub-7', 'Categoria Sub-7 anos', '5', '7'),
    ('f0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'Sub-9', 'Categoria Sub-9 anos', '7', '9'),
    ('a1eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'Sub-11', 'Categoria Sub-11 anos', '9', '11'),
    ('b1eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'Sub-13', 'Categoria Sub-13 anos', '11', '13'),
    ('c1eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'Sub-15', 'Categoria Sub-15 anos', '13', '15');

-- Professores
INSERT INTO teachers (id, school_id, full_name, cpf, email, phone, specialty, categories)
VALUES
    ('d1eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'Carlos Silva', '111.222.333-44', 'carlos@email.com', '(11) 98888-8888', 'Futsal', 'Sub-7,Sub-9'),
    ('e1eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'Ana Santos', '222.333.444-55', 'ana@email.com', '(11) 97777-7777', 'Futebol de Campo', 'Sub-11,Sub-13'),
    ('f1eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'Pedro Lima', '333.444.555-66', 'pedro@email.com', '(11) 96666-6666', 'Futsal', 'Sub-5,Sub-7');

-- Turmas
INSERT INTO classes (id, school_id, category_id, teacher_id, name, days, schedule, max_students)
VALUES
    ('a2eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'e0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'd1eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'Turma Sub-7 Manhã', 'Segunda,Quarta,Sexta', '09:00-10:30', 20),
    ('b2eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'f0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'd1eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'Turma Sub-9 Tarde', 'Terça,Quinta', '14:00-15:30', 25),
    ('c2eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'a1eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'e1eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'Turma Sub-11 Manhã', 'Segunda,Quarta,Sexta', '10:30-12:00', 30),
    ('d2eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'd0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'f1eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'Turma Sub-5 Terça', 'Terça,Quinta', '09:00-10:00', 15);

-- Alunos
INSERT INTO students (id, school_id, category_id, teacher_id, class_id, full_name, birth_date, gender, cpf, guardian_name, guardian_cpf, enrollment_date, status)
VALUES
    ('a3eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'e0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'd1eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'a2eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'Lucas Oliveira', '2017-03-15', 'M', '123.456.789-00', 'João Oliveira', '111.222.333-01', '2024-02-01', 'active'),
    ('b3eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'f0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'd1eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'b2eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'Mia Santos', '2015-07-22', 'F', '234.567.890-11', 'Ana Santos', '222.333.444-02', '2024-02-01', 'active'),
    ('c3eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'a1eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'e1eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'c2eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'Pedro Costa', '2013-01-10', 'M', '345.678.901-22', 'Maria Costa', '333.444.555-03', '2024-02-01', 'active'),
    ('d3eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'd0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'f1eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'd2eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'Sofia Pereira', '2019-05-05', 'F', '456.789.012-33', 'Carlos Pereira', '444.555.666-04', '2024-02-01', 'active'),
    ('e3eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'e0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'd1eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'a2eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'Gabriel Almeida', '2016-11-30', 'M', '567.890.123-44', 'Paula Almeida', '555.666.777-05', '2024-02-01', 'active');

-- Financeiro
INSERT INTO financials (id, school_id, student_id, amount, due_date, payment_date, status)
VALUES
    ('a4eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'a3eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 150.00, '2024-03-10', '2024-03-08', 'paid'),
    ('b4eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'b3eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 150.00, '2024-03-10', NULL, 'overdue'),
    ('c4eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'c3eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 180.00, '2024-03-15', NULL, 'pending'),
    ('d4eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'd3eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 120.00, '2024-03-15', NULL, 'pending'),
    ('e4eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'e3eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 150.00, '2024-04-10', NULL, 'pending');

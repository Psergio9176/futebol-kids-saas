"""
Seed script to populate the database with initial data.
Run: python -m app.database.seed
"""
import asyncio
import uuid
from datetime import date

from app.database.session import async_session
from app.models.school import School
from app.models.user import User
from app.models.category import Category
from app.models.teacher import Teacher
from app.models.class_model import Class
from app.models.student import Student
from app.models.financial import Financial
from app.core.security import hash_password


async def seed():
    async with async_session() as db:
        try:
            school = School(
                id=uuid.uuid4(),
                name="Escola de Futebol FC",
                cnpj="12.345.678/0001-90",
                phone="(11) 99999-9999",
                email="contato@escolafc.com.br",
                address="Rua do Futebol, 123",
            )
            db.add(school)
            await db.flush()

            admin = User(
                id=uuid.uuid4(),
                school_id=school.id,
                email="admin@escolafc.com.br",
                hashed_password=hash_password("admin123"),
                full_name="Administrador",
                role="admin",
            )
            db.add(admin)

            secretary = User(
                id=uuid.uuid4(),
                school_id=school.id,
                email="secretaria@escolafc.com.br",
                hashed_password=hash_password("secretaria123"),
                full_name="Maria Secretaria",
                role="secretary",
            )
            db.add(secretary)

            categories_data = [
                ("Sub-5", "Categoria Sub-5 anos", "3", "5"),
                ("Sub-7", "Categoria Sub-7 anos", "5", "7"),
                ("Sub-9", "Categoria Sub-9 anos", "7", "9"),
                ("Sub-11", "Categoria Sub-11 anos", "9", "11"),
                ("Sub-13", "Categoria Sub-13 anos", "11", "13"),
                ("Sub-15", "Categoria Sub-15 anos", "13", "15"),
            ]

            categories = []
            for name, desc, min_age, max_age in categories_data:
                cat = Category(
                    id=uuid.uuid4(),
                    school_id=school.id,
                    name=name,
                    description=desc,
                    min_age=min_age,
                    max_age=max_age,
                )
                db.add(cat)
                categories.append(cat)

            teachers_data = [
                ("Carlos Silva", "111.222.333-44", "carlos@email.com", "(11) 98888-8888", "Futsal", "Sub-7,Sub-9"),
                ("Ana Santos", "222.333.444-55", "ana@email.com", "(11) 97777-7777", "Futebol de Campo", "Sub-11,Sub-13"),
                ("Pedro Lima", "333.444.555-66", "pedro@email.com", "(11) 96666-6666", "Futsal", "Sub-5,Sub-7"),
            ]

            teachers = []
            for name, cpf, email, phone, spec, cats in teachers_data:
                t = Teacher(
                    id=uuid.uuid4(),
                    school_id=school.id,
                    full_name=name,
                    cpf=cpf,
                    email=email,
                    phone=phone,
                    specialty=spec,
                    categories=cats,
                )
                db.add(t)
                teachers.append(t)

            classes_data = [
                ("Turma Sub-7 Manhã", "Segunda,Quarta,Sexta", "09:00-10:30", 20, categories[1], teachers[0]),
                ("Turma Sub-9 Tarde", "Terça,Quinta", "14:00-15:30", 25, categories[2], teachers[0]),
                ("Turma Sub-11 Manhã", "Segunda,Quarta,Sexta", "10:30-12:00", 30, categories[3], teachers[1]),
                ("Turma Sub-5 Terça", "Terça,Quinta", "09:00-10:00", 15, categories[0], teachers[2]),
            ]

            classes = []
            for name, days, sched, max_st, cat, teacher in classes_data:
                c = Class(
                    id=uuid.uuid4(),
                    school_id=school.id,
                    category_id=cat.id,
                    teacher_id=teacher.id,
                    name=name,
                    days=days,
                    schedule=sched,
                    max_students=max_st,
                )
                db.add(c)
                classes.append(c)

            students_data = [
                ("Lucas Oliveira", date(2017, 3, 15), "M", "123.456.789-00", "João Oliveira", "111.222.333-01", classes[0]),
                ("Mia Santos", date(2015, 7, 22), "F", "234.567.890-11", "Ana Santos", "222.333.444-02", classes[1]),
                ("Pedro Costa", date(2013, 1, 10), "M", "345.678.901-22", "Maria Costa", "333.444.555-03", classes[2]),
                ("Sofia Pereira", date(2019, 5, 5), "F", "456.789.012-33", "Carlos Pereira", "444.555.666-04", classes[3]),
                ("Gabriel Almeida", date(2016, 11, 30), "M", "567.890.123-44", "Paula Almeida", "555.666.777-05", classes[0]),
            ]

            students = []
            for name, bdate, gender, cpf, guardian, gcpf, turma in students_data:
                s = Student(
                    id=uuid.uuid4(),
                    school_id=school.id,
                    category_id=turma.category_id,
                    teacher_id=turma.teacher_id,
                    class_id=turma.id,
                    full_name=name,
                    birth_date=bdate,
                    gender=gender,
                    cpf=cpf,
                    guardian_name=guardian,
                    guardian_cpf=gcpf,
                    enrollment_date=date(2024, 2, 1),
                    status="active",
                )
                db.add(s)
                students.append(s)

            financials_data = [
                (students[0], 150.00, date(2024, 3, 10), date(2024, 3, 8), "paid"),
                (students[1], 150.00, date(2024, 3, 10), None, "overdue"),
                (students[2], 180.00, date(2024, 3, 15), None, "pending"),
                (students[3], 120.00, date(2024, 3, 15), None, "pending"),
                (students[4], 150.00, date(2024, 4, 10), None, "pending"),
            ]

            for student, amount, due, paid, status in financials_data:
                f = Financial(
                    id=uuid.uuid4(),
                    school_id=school.id,
                    student_id=student.id,
                    amount=amount,
                    due_date=due,
                    payment_date=paid,
                    status=status,
                )
                db.add(f)

            await db.commit()
            print("Seed concluído com sucesso!")

        except Exception as e:
            await db.rollback()
            print(f"Erro no seed: {e}")
            raise


if __name__ == "__main__":
    asyncio.run(seed())

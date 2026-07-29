import httpx

BASE = "http://127.0.0.1:8000/api/v1"

# Login
r = httpx.post(f"{BASE}/auth/login", json={"email": "admin@escolafc.com.br", "password": "admin123"})
token = r.json()["access_token"]
headers = {"Authorization": f"Bearer {token}"}
print("=== LOGIN OK ===")
print(f"Token: {token[:40]}...")

# Me
r = httpx.get(f"{BASE}/auth/me", headers=headers)
me = r.json()
print(f"\n=== Me ===")
print(f"User: {me['full_name']} ({me['role']})")

# Dashboard
r = httpx.get(f"{BASE}/dashboard", headers=headers)
d = r.json()
print(f"\n=== Dashboard ===")
print(f"Total Alunos: {d['total_students']}")
print(f"Alunos Ativos: {d['active_students']}")
print(f"Turmas: {d['total_classes']}")
print(f"Professores: {d['total_teachers']}")
print(f"Receita Mensal: R$ {d['monthly_revenue']}")
print(f"Inadimplencia: {d['overdue_payments']}")

# Students
r = httpx.get(f"{BASE}/students", headers=headers)
print(f"\n=== Alunos ===")
for s in r.json()["items"]:
    print(f"  {s['full_name']} ({s['status']})")
print(f"Total: {r.json()['total']}")

# Categories
r = httpx.get(f"{BASE}/categories", headers=headers)
print(f"\n=== Categorias ===")
for c in r.json():
    print(f"  {c['name']}")

# Teachers
r = httpx.get(f"{BASE}/teachers", headers=headers)
print(f"\n=== Professores ===")
for t in r.json()["items"]:
    print(f"  {t['full_name']} - {t['specialty']}")

# Classes
r = httpx.get(f"{BASE}/classes", headers=headers)
print(f"\n=== Turmas ===")
for c in r.json():
    print(f"  {c['name']} - {c['days']} - {c['schedule']}")

# Financial
r = httpx.get(f"{BASE}/financial", headers=headers)
print(f"\n=== Financeiro ===")
for f in r.json():
    print(f"  R$ {f['amount']} - {f['status']} - venc: {f['due_date']}")

# Financial Dashboard
r = httpx.get(f"{BASE}/financial/dashboard", headers=headers)
fd = r.json()
print(f"\n=== Dashboard Financeiro ===")
print(f"Receita Mensal: R$ {fd['monthly_revenue']}")
print(f"Inadimplencia: {fd['overdue_count']}")
print(f"Pendentes: {fd['pending_count']}")
print(f"Pagos: {fd['paid_count']}")

print("\n=== TODOS OS ENDPOINTS FUNCIONANDO! ===")

# 🧩 Django Boilerplate – Digitalizador Base

Este boilerplate serve como **modelo pronto** para novos projetos Django com painel administrativo, dashboard, base geográfica completa e documentação de API.

---

## 🚀 Criação de um novo projeto

### **Passo 1 — Gerar o projeto a partir do boilerplate**

Dentro da pasta onde deseja criar o projeto (ex: `C:\projetos\testefinal`):

```bash
python -m django startproject --template "C:\projetos\digitalizador_base\boilerplate_django_template" nome_do_projeto
```

---

### **Passo 2 — Renomear a pasta principal**

Após a criação, renomeie a pasta:
```
{{ nome_do_projeto }} → nome_do_projeto
```

Isso é essencial para o Django reconhecer o módulo principal (`settings`, `urls`, etc).

---

### **Passo 3 — Instalar dependências e configurar automaticamente**

O boilerplate já inclui o script `setup.sh`, que automatiza toda a configuração inicial:

```bash
bash setup.sh
```

Esse comando faz:
- Criação do ambiente virtual (`.venv`)
- Instalação das dependências (`requirements.txt`)
- Aplicação das migrações (`python manage.py migrate`)
- Importação das fixtures (`countries`, `states`, `cities`)
- Criação opcional do superusuário

> 💡 Se o terminal perguntar “Deseja criar um superusuário agora?”, responda `s` e informe o e-mail e senha.

---

### **Passo 4 — Rodar o servidor**

Depois que o setup terminar, rode:

```bash
python manage.py runserver
```

Acesse:
👉 [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

Faça login com o superusuário criado.

---

## 🧩 Base geográfica inclusa (Locations)

O boilerplate traz todos os dados do Brasil prontos:

- País: Brasil  
- 27 Estados (26 + DF)  
- 5.570 Cidades (dados oficiais do IBGE)

Os arquivos estão em:
```
locations/fixtures/
├── countries.json
├── states.json
└── cities.json
```

Caso queira importar manualmente:

```bash
python manage.py loaddata locations/fixtures/countries.json
python manage.py loaddata locations/fixtures/states.json
python manage.py loaddata locations/fixtures/cities.json
```

---

## 🧰 Recursos inclusos

- 🎨 **Jazzmin Admin** totalmente configurado  
- 📊 Dashboard com gráficos de usuários e cidades  
- 🗺️ Base completa de localização (país, estados e cidades)  
- ⚙️ Módulo de configurações do site (`configurations`)  
- 👤 Sistema de autenticação com e-mail  
- 🧾 API REST documentada (Swagger e Redoc via DRF Spectacular)  
- 🧠 Estrutura pronta para novos apps e integrações  

---

## ⚙️ Requisitos

- Python **3.12+**
- Django **5.2+**
- Sistema operacional: Windows, Linux ou macOS

---

## 💡 Dica para desenvolvedores

Se quiser refazer o setup manualmente, siga:
```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py loaddata locations/fixtures/*.json
python manage.py runserver
```

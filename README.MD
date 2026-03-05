<div align="center">
  <img src="https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=green" />
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white" />
  <img src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white" />
</div>

<div align="center">
  <h1>🏢 BaseAdmin</h1>
  <p><i>Arquitetura corporativa em Django para sistemas escaláveis, SaaS e APIs robustas.</i></p>
</div>

<br/>

**BaseAdmin** é uma infraestrutura limpa, flexível e orientada a negócios para desenvolvimento em Django. Projetada com foco em segurança, integração com estrutura geográfica local e componentes essenciais para aplicações comerciais modernas.

---

## 🔥 Por que o BaseAdmin?

Enquanto muitos boilerplates focam em ferramentas isoladas, o BaseAdmin traz a **integração arquitetural** necessária para aplicações do mundo real (como ERPs, CRMs e Portais de Gestão):

*   **Estrutura Geográfica Avançada:** Módulos de *locations* nativamente integrados, pensados para o escopo do Brasil (Estados, Cidades, CEPs).
*   **Gestão de Configurações:** Um módulo centralizado (`configurations`) para gerenciar as definições de ambiente e parâmetros de negócio com facilidade.
*   **Autenticação Customizada:** Custom User Model robusto (`accounts`), facilitando a extensão com novas regras de permissão.
*   **Monitoramento e Logs Estruturados:** Arquitetura que permite uma fácil visualização de falhas.

---

## 🏗️ Como a Estrutura é Dividida

A separação de responsabilidades foi projetada para lidar com a complexidade em sistemas comerciais:

*   **`accounts/`**: Autenticação customizada, gerenciamento de perfil.
*   **`locations/`**: Dados de localidades e endereços integrados aos usuários ou entidades do sistema.
*   **`configurations/`**: Chave-valor e parâmetros globais.
*   **`logs/`**: Estruturas de registro de atividades de auditoria e falhas.
*   **`templates/` & `static/`**: Preparação pronta para injeção do front-end com os padrões do Django.
*   **`scripts/`**: Automação de tarefas e deployments (`setup.sh`).

---

## ⚙️ Começando o Desenvolvimento

A inicialização do seu novo projeto em cima do BaseAdmin pode ser feita através de scripts automatizados:

### 1. Preparando o Ambiente
Para rodar este template, garanta que você tenha o Python 3.10+ instalado e, em seguida:

```bash
git clone https://github.com/rogeriokostha/baseadmin.git seu_projeto
cd seu_projeto
```

### 2. Configurações de Ambiente (ENV)
Crie e preencha as suas chaves de ambiente a partir do exemplo:
```bash
cp .env.example .env
```

### 3. Setup Rápido com Docker
Recomendamos rodar pelo Docker para maior consistência:
```bash
docker-compose up --build -d
```

*(Alternativamente, utilize o script `setup.sh` contido na pasta script / raiz para setups manuais otimizados em Linux).*

---

## 🤝 Como Contribuir

Pull requests são sempre bem-vindos! Para grandes mudanças, por favor, abra primeiro uma issue para discutirmos o que você gostaria de mudar. 

## 🧠 Autor
**Rogerio Costa | Digitalizador de Ideias**
*   **LinkedIn:** [rogeriokostha](https://www.linkedin.com/in/rogeriokostha/)
*   **Site:** [Digitalizador de Ideias](http://www.digitalizadordeideias.com.br)
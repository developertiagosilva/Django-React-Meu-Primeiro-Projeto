# Django + React: Meu Primeiro Projeto 🚀

Este projeto é um ponto de partida prático e didático para aprender a integrar as duas ferramentas mais populares do desenvolvimento web: **Django** (Python) no back-end e **React** (JavaScript) no front-end.

O projeto demonstra o conceito de **SPA (Single Page Application)** de forma simples: o Django serve uma única página base em HTML e o React assume o controle da interface, permitindo a navegação entre duas páginas diferentes instantaneamente, sem precisar recarregar o navegador.

---

## 🛠️ Tecnologias Utilizadas

*   **Back-end:** [Django](https://www.djangoproject.com/) (Python)
*   **Front-end:** [React 18](https://react.dev/) (carregado via CDN)
*   **Compilador JS:** [Babel](https://babeljs.io/) (para traduzir a sintaxe JSX no navegador)
*   **Design:** CSS3 responsivo com fontes do sistema

---

## 📂 Estrutura do Projeto

```text
meu-projeto/
│
├── core/                   # Configurações do projeto Django (settings, urls, etc.)
├── app_react/              # Aplicativo que entrega a nossa interface
│   ├── templates/
│   │   └── app_react/
│   │       └── index.html  # Página base única onde o React renderiza as telas
│   ├── views.py            # Entrega o template para o navegador
│   └── urls.py             # Rotas do app_react
│
├── manage.py               # Utilitário do Django
└── .venv/                  # Ambiente virtual do Python
```
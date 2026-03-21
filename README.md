# 🚀 Pokédex Django + Docker

Uma aplicação de Pokédex moderna que consome a [PokeAPI](https://pokeapi.co/) para buscar imagens e tipos automaticamente, rodando totalmente em containers Docker.

# 🛠️ Tecnologias Utilizadas
* **Python / Django**: Backend e lógica.
* **PostgreSQL**: Banco de dados relacional.
* **Docker / Docker-Compose**: Virtualização do ambiente.
* **HTML5 / CSS3**: Layout responsivo com Grid e Cards.
* **PokeAPI**: Integração para dados de Pokémons.

---

# 🌐 Integração com API Externa (PokeAPI)

O coração desta aplicação é a integração com a **[PokeAPI](https://pokeapi.co/)**. Graças a ela, o usuário não precisa fazer upload de imagens manualmente.

### Como a integração funciona no projeto:
1. Ao cadastrar um novo Pokémon, o sistema utiliza o **nome** fornecido no formulário.
2. O Django faz uma requisição para o endpoint: `https://pokeapi.co/api/v2/pokemon/{nome_do_pokemon}`.
3. O sistema captura automaticamente o link da **imagem oficial** (sprite) e o **tipo** do Pokémon.
4. Esses dados são persistidos no banco de dados PostgreSQL para carregamento rápido na galeria.

⚠️ Importante: Certifique-se de digitar o nome do Pokémon em inglês e corretamente (ex: `bulbasaur`, `mewtwo`) para que a busca automática funcione.

---

# 🚀 Guia de Instalação Passo a Passo

# 📋 Pré-requisitos
* Docker Desktop instalado e em execução (aberto).
* Git instalado para clonar o repositório.

⚠️ Importante: Certifique-se de que o ícone do Docker está visível na sua barra de tarefas antes de prosseguir com os comandos abaixo.

1. Clonagem e Configuração
Abra seu terminal e execute os comandos abaixo:
git clone https://github.com/Pedro-Brazz/wsBackend-Fabrica26.1


2. Inicialização com Docker
Este passo irá baixar as imagens e subir os serviços de Web e Banco de Dados:

Bash
docker-compose up -d --build

3. Preparação do Ambiente (Executar apenas na primeira vez)
Com os containers rodando, precisamos preparar o banco e os arquivos de estilo:

Bash

# 1. Gera os arquivos de migração (Caso não existam no repo)
docker-compose exec web python manage.py makemigrations poke

# 2. Cria as tabelas no Postgres
docker-compose exec web python manage.py migrate
* Nota: Se o comando migrate der erro de conexão, aguarde 10 segundos para o banco de dados inicializar e tente novamente.

# 3. Cria seu usuário de acesso (Admin)
docker-compose exec web python manage.py createsuperuser

# 4. Coleta os arquivos CSS para a pasta estática
docker-compose exec web python manage.py collectstatic --noinput

---

# 🗄️ Acesso ao Banco de Dados
Interface Visual (Django Admin)
Acesse http://localhost:8000/admin e utilize as credenciais criadas no passo anterior. É a forma mais segura de gerenciar Trainers e Pokemons.

Linha de Comando (PSQL)
Se desejar acessar o terminal do banco de dados diretamente:

Bash
docker-compose exec db psql -U admin -d pokedex_db

* \dt : Lista tabelas.

* SELECT * FROM poke_pokemon; : Consulta pokémons salvos.

---

# 🔗 Endpoints da Aplicação

| Funcionalidade          | Rota (URL)                    | Método | Descrição                                      |
|:------------------------|:------------------------------|:-------|:-----------------------------------------------|
| **Lista de Pokémons** | `/`                           | `GET`  | Visualiza todos os Pokémons capturados (Cards).|
| **Capturar Pokémon** | `/create/`                    | `GET`  | Abre o formulário de cadastro.                 |
| **Salvar no Banco** | `/create/`                    | `POST` | Envia os dados e busca imagem na PokeAPI.      |
| **Editar Pokémon** | `/update/<int:id>/`           | `GET`  | Abre o formulário de edição do Pokémon.        |
| **Atualizar Dados** | `/update/<int:id>/`           | `POST` | Salva as alterações feitas no Pokémon.         |
| **Soltar Pokémon** | `/delete/<int:id>/`           | `POST` | Remove o Pokémon permanentemente do banco.     |
| **Painel de Controle** | `/admin/`                     | `GET`  | Interface do Django para gestão avançada.      |

---

# Imagens do Projeto
![Home](./pokedex.png)
![Centro de captura](./pokedex1.png)
![Pokedex](./pokedex2.png)

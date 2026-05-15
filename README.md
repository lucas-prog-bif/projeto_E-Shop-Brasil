**projeto_E-Shop-Brasil**
projeto para faculdade unifecaf (disciplina advanced databases and big data)
------#---------#--------#-----------#---------#---------#----------#-------------#----------#----------

**Oque é este projeto**?

# este trabalho apresenta uma solução para a empresa E-Shop Brasil, que lida com um volume gigante de 5 milhões de clientes. Criei uma aplicação que usa MongoDB para guardar as informações e uma interface em Streamlit para gerenciar tudo em tempo real.
------#---------#--------#-----------#---------#---------#----------#-------------#----------#----------


**oque eu usei:**

# Docker & MongoDB: Para rodar o banco de dados NoSQL de forma rápida e segura.

# Python (Streamlit & Pandas): Para criar o site e mostrar os gráficos dos pedidos.

# Faker: Para gerar milhares de dados de teste e simular o movimento real da loja.
------#---------#--------#-----------#---------#---------#----------#-------------#----------#----------

**Como o sistema funciona:**

# Cadastro: Dá para inserir pedidos manualmente ou gerar centenas de uma vez para testar o banco.

# Dashboard: O sistema calcula o faturamento e mostra quais regiões estão comprando mais.

# Segurança e LGPD: Usei o Docker para isolar os dados e o Faker para não expor dados reais de clientes no desenvolvimento.
------#---------#--------#-----------#---------#---------#----------#-------------#----------#----------

**Gestão Completa (CRUD)**

# Create: Cadastro individual ou em massa (Big Data).

# Read: Visualização de métricas e gráficos analíticos.

# Update: Edição manual de nomes, valores e status dos pedidos.

# Delete: Exclusão individual de registros ou limpeza total da base.

------#---------#--------#-----------#---------#---------#----------#-------------#----------#----------

**Como rodar:**

# Subir o banco: docker-compose up -d

# Instalar bibliotecas: pip install -r requirements.txt

# Abrir o app: streamlit run app.py



import streamlit as st
from pymongo import MongoClient
import pandas as pd
from faker import Faker

# Conexão com o MongoDB do Docker
# container 'eshop_mongodb' está rodando!
client = MongoClient("mongodb://localhost:27017/")
db = client["eshop_brasil"]
collection = db["pedidos"]
fake = Faker('pt_BR')

st.set_page_config(page_title="E-Shop Brasil - Big Data", layout="wide")

st.title("🚀 E-Shop Brasil - Gestão de Dados & Big Data")
st.markdown("---")

# Menu Lateral
menu = ["Dashboard", "Inserir Pedido", "Gerar Dados em Massa", "Gerenciar Banco"]
choice = st.sidebar.selectbox("Escolha uma opção", menu)

# dashboard

if choice == "Dashboard":
    st.subheader("📊 Análise Logística e de Vendas")
    dados_mongo = list(collection.find())
    
    if dados_mongo:
        df = pd.DataFrame(dados_mongo)
        
        # Métricas
        c1, c2 = st.columns(2)
        c1.metric("Total de Pedidos", len(df))
        c2.metric("Faturamento", f"R$ {df['valor'].sum():,.2f}")

        # Gráfico (Essencial para Logística)
        st.write("### 🚛 Pedidos por Região")
        st.bar_chart(df['regiao'].value_counts())

        # Tabela
        st.write("### Base de Dados Atual")
        st.dataframe(df.drop(columns=['_id']), use_container_width=True)
    else:
        st.info("O banco está vazio.")

# opção de inserir pedido manual
elif choice == "Inserir Pedido":
    st.subheader("📝 Cadastrar Pedido Individual")
    with st.form("form_pedido"):
        nome = st.text_input("Nome do Cliente")
        produto = st.selectbox("Produto", ["Smartphone", "Notebook", "Camisa", "Tênis", "Monitor"])
        valor = st.number_input("Valor do Produto", min_value=0.0)
        regiao = st.selectbox("Região de Entrega", ["Norte", "Sul", "Sudeste", "Nordeste", "Centro-Oeste"])
        submit = st.form_submit_button("Salvar no MongoDB")
        
        if submit:
            dados = {
                "cliente": nome, 
                "produto": produto, 
                "valor": valor, 
                "regiao": regiao,
                "status": "Processando"
            }
            collection.insert_one(dados)
            st.success(f"Pedido de {nome} registrado!")

# geração de dados em massa
elif choice == "Gerar Dados em Massa":
    st.subheader("🧪 Simulação de Fluxo de Big Data")
    st.write("Simule a entrada de milhares de pedidos para testar a escalabilidade do MongoDB.")
    
    quantidade = st.slider("Quantidade de pedidos para gerar", 10, 500, 50)
    
    if st.button(f"Gerar {quantidade} Pedidos Agora"):
        progress_bar = st.progress(0)
        pedidos_fake = []
        
        for i in range(quantidade):
            novo_pedido = {
                "cliente": fake.name(),
                "produto": fake.random_element(elements=("Smartphone", "Notebook", "Camisa", "Tênis", "Monitor")),
                "valor": round(fake.random_number(digits=4) / 10, 2),
                "regiao": fake.random_element(elements=("Norte", "Sul", "Sudeste", "Nordeste", "Centro-Oeste")),
                "status": "Entregue"
            }
            pedidos_fake.append(novo_pedido)
            progress_bar.progress((i + 1) / quantidade)
            
        collection.insert_many(pedidos_fake)
        st.success(f"Sucesso! {quantidade} pedidos inseridos no NoSQL.")

# opçao de deletar dados
elif choice == "Gerenciar Banco":
    st.subheader("⚙️ Central de Gerenciamento de Dados")
    dados_mongo = list(collection.find())

    if dados_mongo:
        
        st.write("### ✏️ Edição e Exclusão Individual")
        
        # Concatenação para identificação
        opcoes = {str(item['_id']): f"{item['cliente']} - R$ {item['valor']}" for item in dados_mongo}
        id_sel = st.selectbox("Selecione o registro para modificar:", options=list(opcoes.keys()), format_func=lambda x: opcoes[x])
        
        # Busca os dados atuais do registro selecionado para preencher os campos
        from bson.objectid import ObjectId
        item_atual = collection.find_one({"_id": ObjectId(id_sel)})

        with st.expander("Abrir formulário de edição"):
            novo_nome = st.text_input("Editar Nome", value=item_atual['cliente'])
            novo_valor = st.number_input("Editar Valor", value=float(item_atual['valor']))
            novo_status = st.selectbox("Editar Status", ["Pendente", "Pago", "Enviado", "Entregue"], 
                                       index=["Pendente", "Pago", "Enviado", "Entregue"].index(item_atual.get('status', 'Pendente')))
            
            c1, c2 = st.columns(2)
            with c1:
                if st.button("💾 Salvar Alterações"):
                    collection.update_one(
                        {"_id": ObjectId(id_sel)}, 
                        {"$set": {"cliente": novo_nome, "valor": novo_valor, "status": novo_status}}
                    )
                    st.success(f"✅ Pedido de {novo_nome} atualizado com sucesso!")
                    st.rerun()
            with c2:
                if st.button("🗑️ EXCLUIR REGISTRO"):
                    collection.delete_one({"_id": ObjectId(id_sel)})
                    st.toast(f"Registro removido!") # Mensagem rápida
                    st.warning("⚠️ O registro foi excluído permanentemente.")
                    st.rerun()

        # limpeza em massa
        st.markdown("---")
        st.write("### 🚨 Operações em Massa")
        if st.button("LIMPAR TODO O BANCO DE DADOS"):
            collection.delete_many({})
            st.error("💥 Todos os 5 milhões de registros simulados foram apagados!")
            st.rerun()
    else:
        st.info("Não há dados para gerenciar.")

        
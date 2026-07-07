import streamlit as st
import pandas as pd
from datetime import datetime
import os

st.set_page_config(page_title="Bairro Conectado", page_icon="💬", layout="centered")

DB_FILE = "respostas_comunidade.csv"

if not os.path.exists(DB_FILE):
    df = pd.DataFrame(columns=["Timestamp", "Nome", "Opcao_Selecionada", "Resposta_Texto", "Contato"])
    df.to_csv(DB_FILE, index=False)

st.title("💬 Bairro Conectado")
st.caption("MX Linux Local Server — Diagnóstico de Pertencimento")
st.divider()

# Formulário de Entrada
st.subheader("Olá! Que bom ter você por aqui. 👋")
nome = st.text_input("Para começarmos, como você se chama?", key="nome_input")

if nome:
    st.success(f"Muito prazer, {nome}!")
    opcao = st.radio(
        "Selecione uma opção para interagir com a comunidade:",
        ["Selecione...", "💡 Minha Ideia para o Bairro", "🎨 O que Nosso Bairro Tem de Melhor?", "🤝 Quero Participar Ativamente"],
        index=0
    )
    
    if opcao != "Selecione...":
        st.divider()
        resposta_texto = ""
        contato = "Não informado"
        
        if opcao == "💡 Minha Ideia para o Bairro":
            resposta_texto = st.text_area("Em poucas palavras, qual é a sua ideia ou plano para melhorar o nosso bairro hoje?")
        elif opcao == "🎨 O que Nosso Bairro Tem de Melhor?":
            resposta_texto = st.text_area("Para você, qual é o maior patrimônio ou o lugar que mais gera orgulho no nosso bairro?")
        elif opcao == "🤝 Quero Participar Ativamente":
            contato = st.text_input("Qual a melhor forma ou contato (WhatsApp/Instagram) para falarmos com você?")
            resposta_texto = "Deseja participar ativamente das ações locais."
            
        if st.button("Enviar Resposta 🚀"):
            if resposta_texto or contato != "Não informado":
                nova_resposta = {
                    "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "Nome": nome,
                    "Opcao_Selecionada": opcao,
                    "Resposta_Texto": resposta_texto,
                    "Contato": contato
                }
                df_atual = pd.read_csv(DB_FILE)
                df_atual = pd.concat([df_atual, pd.DataFrame([nova_resposta])], ignore_index=True)
                df_atual.to_csv(DB_FILE, index=False)
                st.balloons()
                st.success(f"Registro concluído com sucesso, {nome}!")
            else:
                st.warning("Por favor, preencha o campo antes de enviar.")

# PAINEL ADMINISTRATIVO EVOLUÍDO (Exibir no telão)
if st.sidebar.checkbox("Painel Gerencial (Apresentação)"):
    st.sidebar.subheader("📊 Métricas de Engajamento")
    
    if os.path.exists(DB_FILE):
        dados = pd.read_csv(DB_FILE)
        total_respostas = len(dados)
        
        # Exibição de Métricas Rápidas
        col1, col2 = st.sidebar.columns(2)
        col1.metric("Total de Votos", total_respostas)
        
        if total_respostas > 0:
            # Gráfico de Barras com a distribuição de interesses
            contagem_opcoes = dados["Opcao_Selecionada"].value_counts()
            st.sidebar.bar_chart(contagem_opcoes)
            
            # Mapeamento rápido de palavras-chave mais comuns (Texto Livre)
            st.sidebar.subheader("📝 Termos Mais Citados")
            textos = " ".join(dados["Resposta_Texto"].dropna().astype(str)).lower()
            # Filtro simples de palavras irrelevantes (stop words básicas)
            palavras = [p for p in textos.split() if len(p) > 3 and p not in ["para", "comunidade", "bairro", "melhor"]]
            if palavras:
                freq_palavras = pd.Series(palavras).value_counts().head(5)
                st.sidebar.dataframe(freq_palavras, column_config={"_index": "Palavra", "0": "Frequência"})
        
        st.sidebar.subheader("📋 Dados Brutos")
        st.sidebar.dataframe(dados)


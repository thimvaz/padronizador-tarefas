import streamlit as st

st.set_page_config(page_title="Gerador de Nomes", page_icon="🏷️", layout="centered")

st.title("🏷️ Padronizador de Arquivos")
st.markdown("Selecione os dados abaixo para gerar o nome padronizado do arquivo antes de enviá-lo para o Google Drive.")
st.divider()

# Listas de opções (você pode adicionar mais disciplinas se precisar)
SERIES = ["6º Ano", "7º Ano", "8º Ano", "9º Ano"]
DISCIPLINAS = ["Produção de Texto", "Leitura e Interpretação", "Estudos da Língua", "Matemática", "Ciências", "Ciências A", "Ciências B", "Ciências C",  "História", "Geografia", "Inglês", "Arte", "Educação Física"]
TIPOS = ["dose mínima", "dose para leão", "Padrão"]

c1, c2 = st.columns(2)

with c1:
    disciplina = st.selectbox("📚 Disciplina", DISCIPLINAS)
    serie = st.selectbox("🎓 Série", SERIES)

with c2:
    modulo = st.number_input("🎯 Módulo", min_value=1, max_value=50, step=1)
    tipo = st.selectbox("⚙️ Tipo de Tarefa", TIPOS)

# Lógica de montagem do nome
if tipo == "Padrão":
    nome_gerado = f"{disciplina.upper()} - {serie} - módulo {modulo}.xlsx"
else:
    nome_gerado = f"{disciplina.upper()} - {serie} - {tipo} - módulo {modulo}.xlsx"

st.divider()
st.subheader("Nome Gerado:")

# O st.code cria uma caixa escura com um botão de "Copiar" automático no canto direito!
st.code(nome_gerado, language="text")

st.info("💡 **Dica:** Passe o mouse sobre a caixa escura acima e clique no ícone de prancheta no canto superior direito para copiar o nome.")

# ── Rodapé ───────────────────────────────────────────────────────────────────
st.markdown("""
    <hr style='margin-top: 50px; margin-bottom: 20px;'>
    <div style='text-align: center; color: #888888; font-size: 14px; padding-bottom: 20px;'>
        Ferramenta de Apoio - Colégio Criarte
    </div>
""", unsafe_allow_html=True)

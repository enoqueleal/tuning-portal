import streamlit as st
import pandas as pd

# Carregar dados do arquivo JSON
df = pd.read_json('data.json')

# Converter execution_date para datetime
df['execution_date'] = pd.to_datetime(df['execution_date'], format='%d/%m/%Y')

st.title("Dashboard de Performance de APIs")
st.header("Dados de Performance das APIs")
st.dataframe(df)

# Filtros
st.header("Filtros")
col1, col2 = st.columns(2)

with col1:
    apis = df['api'].unique()
    selected_apis = st.multiselect("Selecione as APIs", apis, default=apis)

with col2:
    methods = df['method'].unique()
    selected_methods = st.multiselect("Selecione os Métodos", methods, default=methods)

# Aplicar filtros
df_filtered = df[df['api'].isin(selected_apis) & df['method'].isin(selected_methods)]

st.header("Dados Filtrados")

# Paginação
records_per_page = 5
total_records = len(df_filtered)
total_pages = (total_records // records_per_page) + (1 if total_records % records_per_page > 0 else 0)

if 'page' not in st.session_state:
    st.session_state.page = 1

col1, col2, col3 = st.columns([1, 2, 1])
with col1:
    if st.button("Anterior") and st.session_state.page > 1:
        st.session_state.page -= 1
with col2:
    st.write(f"Página {st.session_state.page} de {total_pages}")
with col3:
    if st.button("Próxima") and st.session_state.page < total_pages:
        st.session_state.page += 1

start_idx = (st.session_state.page - 1) * records_per_page
end_idx = start_idx + records_per_page
df_page = df_filtered.iloc[start_idx:end_idx]

st.dataframe(df_page)

# Gráfico de linha - TPS ao longo do tempo
st.subheader("TPS ao Longo do Tempo")
if not df_filtered.empty:
    tps_pivot = df_filtered.pivot(index='execution_date', columns='api', values='TPS')
    st.line_chart(tps_pivot)
else:
    st.write("Nenhum dado encontrado com os filtros aplicados.")

# Gráfico de linha - P95 ao longo do tempo
st.subheader("P95 ao Longo do Tempo")
if not df_filtered.empty:
    p95_pivot = df_filtered.pivot(index='execution_date', columns='api', values='P95')
    st.line_chart(p95_pivot)
else:
    st.write("Nenhum dado encontrado com os filtros aplicados.")

st.header("Métricas Gerais")
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Total de Registros", len(df))
with col2:
    st.metric("TPS Médio Geral", round(df['TPS'].mean(), 2))
with col3:
    st.metric("P95 Médio Geral", round(df['P95'].mean(), 2))
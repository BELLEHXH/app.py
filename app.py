import json
from pathlib import Path
from datetime import datetime

import streamlit as st 


ARQUIVO_MENSAGENS = Path("mensagens.json")

st.set_page_config(layout="wide",page_icon="❤️")

def carregar_mensagens():  #buscar mensagen do arquivo
    if not ARQUIVO_MENSAGENS.exists():
        return []
    try: 
        whit open(ARQUIVO_MENSAGENS,"r",encoding="utf-8") as arquivo
             return json.load(arquivo)
    except json.JSONDecodeError:
        return[]

def salvar_mensagens(mensagens): #salvar mensagens no arquivo
    whith open (ARQUIVO_MENSAGENS,"w",encoding="utf-8") as arquivo>
    json.dump(mensagens,arquivo,indent=4, ensure_ascii=False)

def adicionar_mensagens(usarname,mensagem): #adicionar mensagens a lista de mensagens
mensagens = carregar _mensagens()

horario =datetime.now(.strftime("%d/%m%Y, %H:%M:%S"))

mensagens.append(("time: horario,
                  "username": username
                  "mensagen":mensagens
salvar_mensagens(mensagens)

st.title("chat publico")
usarname = st.sidebar.text_input("nome do usuario", key="username",value="anonimo")
st.button("Teste",type="primary")

#area de chat
@st.fragment(run_every=3)
def renderizar_chat():
    mensagens = carregar_mensagens()
    with st.container(border=True,height=500):
        for msg in mensagens:
            st.write(f"{msg["time"]} -{msg["username"]}: {msg["mensagem"]}")
renderizar_chat()

if entrada_mensagen:
    adicionar_mensagens(username,entrada_mensagem)
    st.rerun()
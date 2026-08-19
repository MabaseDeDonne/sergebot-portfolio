# =========================================================
# SERGEBOT AI PORTFOLIO
# APP.PY V7 PREMIUM CORRIGE
# PARTIE 1/3
# =========================================================


import streamlit as st
import os
import time

import ia_assistant as ia

# =========================================================
# FICHIERS ET CONTACTS
# =========================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CV_FILE = os.path.join(BASE_DIR, "CV_K_Dadjo_M_Serge_Architecte_IA.pdf")

PHONE = "+225 07 09 39 14 66"
WHATSAPP = "+225 07 09 39 14 66"
EMAIL = "sergeokoffi11@gmail.com"



# =========================================================
# CONFIGURATION PAGE
# =========================================================


st.set_page_config(

    page_title="K. Dadjo M. Serge | AI Engineer",

    page_icon="",

    layout="wide"

)



# =========================================================
# CHARGEMENT CSS
# =========================================================


def load_css():

    try:

        with open(

            "style.css",

            "r",

            encoding="utf-8"

        ) as file:


            st.markdown(

                f"<style>{file.read()}</style>",

                unsafe_allow_html=True

            )


    except FileNotFoundError:


        st.warning(
            "⚠️ Le fichier style.css est introuvable."
        )



load_css()




# =========================================================
# MEMOIRE CONVERSATION
# =========================================================


if "messages" not in st.session_state:


    st.session_state.messages = [


        {

            "role":"assistant",

            "content":

"""
 Bonjour, je suis **SergeBot AI** 

Posez-moi vos questions sur :

 Les projets réalisés

 Les compétences techniques

 Les solutions IA proposées

Je suis à votre écoute.
"""

        }

    ]



if "ask_ai" not in st.session_state:

    st.session_state.ask_ai = False




# =========================================================
# NAVBAR
# =========================================================


st.markdown(

"""
<div class="navbar">
<span>Accueil</span>
<span>Projets</span>
<span>Expertise</span>
<span>CV</span>
<span>SergeBot</span>
<span>Contact</span>
</div>
""",

unsafe_allow_html=True

)




# =========================================================
# HERO SECTION
# =========================================================


left,right = st.columns(

    [2.3,1],

    gap="large"

)



with left:


    st.markdown(

"""
<div class="hero">
<span class="hero-badge">
 Disponible pour projets IA & logiciels
</span>
<h1>
K. Dadjo M. Serge
</h1>
<h2 class="hero-role">
Ingénieur Logiciel
<br>
Architecte IA • Développeur Python
</h2>
<p class="hero-description">
Je conçois des solutions IA et logicielles sur mesure —
des architectures robustes aux applications métier qui
font vraiment gagner du temps aux entreprises.
</p>
</div>
""",

unsafe_allow_html=True

)




    st.markdown(
        "###  Solutions que je développe"
    )



    c1,c2 = st.columns(2)



    with c1:


        st.success(" Agents IA autonomes")

        st.success(" Applications Python")

        st.success(" Applications Web")



    with c2:


        st.success(" ERP & logiciels métier")

        st.success("⚙️ Automatisation")

        st.success(" Intelligence Artificielle")



    cv,contact = st.columns(2)

    with cv:

        if os.path.exists(CV_FILE):

            with open(CV_FILE, "rb") as cv_file:

                st.download_button(
                    "Télécharger mon CV",
                    data=cv_file.read(),
                    file_name="CV_K_Dadjo_M_Serge_Architecte_IA.pdf",
                    mime="application/pdf",
                    use_container_width=True,
                    key="cv_download_hero"
                )

        else:

            st.info(
                "Ajoutez CV_K_Dadjo_M_Serge_Architecte_IA.pdf dans le même dossier que app.py."
            )

    with contact:

        st.link_button(
            "Me contacter sur WhatsApp",
            "https://wa.me/2250709391466",
            use_container_width=True
        )

with right:

    if os.path.exists("photo_serge.jpg"):

        st.image(
            "photo_serge.jpg",
            use_container_width=True
        )

    else:

        st.info(
            "Ajoutez photo_serge.jpg"
        )

    st.markdown(
    """
    <div class="card">
    <h3>
    ‍ Profil technique
    </h3>
    <p>
     Python
    <br>
    ⚙️ C / C++
    <br>
     PHP
    <br>
    ️ MySQL
    <br>
     LangChain
    <br>
     Agents IA
    <br>
     Développement IA
    </p>
    </div>
""",
    unsafe_allow_html=True
    )
# =========================================================
# CV & CONTACT
# =========================================================

st.markdown(
"""
<div class="section">
CV & Contact
</div>
""",
unsafe_allow_html=True
)

cv_col, contact_col = st.columns(2)

with cv_col:

    st.markdown(
    """
    <div class="card">
        <h3>Mon profil professionnel</h3>
        <p>
        Ingénieur Logiciel & Architecte IA, développeur indépendant spécialisé
        dans les logiciels, applications Web, solutions IA, automatisation,
        architectures multi-agents et applications métier.
        </p>
        <p>
        Le CV présente les projets réalisés, les compétences techniques,
        la formation et la certification.
        </p>
    </div>
""",
    unsafe_allow_html=True
    )

    if os.path.exists(CV_FILE):

        with open(CV_FILE, "rb") as cv_file:

            st.download_button(
                "Télécharger mon CV",
                data=cv_file.read(),
                file_name="CV_K_Dadjo_M_Serge_Architecte_IA.pdf",
                mime="application/pdf",
                use_container_width=True,
                key="cv_download_section"
            )

    else:

        st.warning(
            "Le fichier CV_K_Dadjo_M_Serge_Architecte_IA.pdf doit être placé dans le même dossier que app.py."
        )

with contact_col:

    st.markdown(
    f"""
    <div class="card">
        <h3>Contact</h3>
        <p><strong>Téléphone :</strong> {PHONE}</p>
        <p><strong>WhatsApp :</strong> {WHATSAPP}</p>
        <p><strong>Email :</strong> {EMAIL}</p>
        <p>Disponible pour projets IA, logiciels, applications Web,
        applications mobiles et solutions d'entreprise.</p>
    </div>
""",
    unsafe_allow_html=True
    )

    st.link_button(
        "Discuter sur WhatsApp",
        "https://wa.me/2250709391466",
        use_container_width=True,
        key="whatsapp_contact_section"
    )


# =========================================================
# DOMAINES D'EXPERTISE
# =========================================================


st.markdown(

"""
<div class="section">
‍ Domaines d'expertise
</div>
""",

unsafe_allow_html=True

)



a,b,c = st.columns(3)



expertises = [


(
" Intelligence Artificielle",

"LLM, Agents IA, automatisation intelligente et assistants métiers."
),


(
"⚙️ Développement Logiciel",

"Python, C++, PHP, API et architectures performantes."
),


(
" Solutions Entreprises",

"ERP, Data, applications professionnelles et digitalisation."
)

]



for col,data in zip(

    [a,b,c],

    expertises

):


    with col:


        st.markdown(

f"""
<div class="card">
<h3>
{data[0]}
</h3>
<p>
{data[1]}
</p>
</div>
""",

unsafe_allow_html=True

)




# =========================================================
# PROJETS REALISES
# =========================================================


st.markdown(

"""
<div class="section">
 Projets réalisés
</div>
""",

unsafe_allow_html=True

)



projects = [


(
" Chef d'Orchestre IA",

"Multi-Agent",

"Architecture IA capable de coordonner plusieurs agents spécialisés.",

"Python • LLM • LangChain"

),


(
" Agent WhatsApp IA",

"Automatisation",

"Assistant intelligent pour gérer les échanges clients.",

"Python • API WhatsApp • IA"

),


(
" Dashboard Data IA",

"Business Intelligence",

"Analyse automatique et visualisation des données.",

"Pandas • Python"

),


(
"⚙️ ERP Gestion Stock",

"Logiciel Métier",

"Application hybride bureau et Web connectée à MySQL.",

"C++ • PHP • MySQL"

)

]



p1,p2 = st.columns(2)



for index,project in enumerate(projects):


    container = p1 if index % 2 == 0 else p2



    with container:


        st.markdown(

f"""
<div class="project">
<span class="tag">
{project[1]}
</span>
<h3>
{project[0]}
</h3>
<p>
{project[2]}
</p>
<p class="tech">
️ {project[3]}
</p>
</div>
""",

unsafe_allow_html=True

)




# =========================================================
# STACK TECHNIQUE
# =========================================================


st.markdown(

"""
<div class="section">
 Stack technique
</div>
""",

unsafe_allow_html=True

)



x,y,z = st.columns(3)



with x:


    st.markdown(

"""
<div class="card">
<h3>
 Développement
</h3>
 Python
<br>
⚙️ C / C++
<br>
 PHP
<br>
 HTML CSS
</div>
""",

unsafe_allow_html=True

)



with y:


    st.markdown(

"""
<div class="card">
<h3>
 Intelligence Artificielle
</h3>
 LLM
<br>
 Agents IA
<br>
 LangChain
<br>
️ Prompt Engineering
</div>
""",

unsafe_allow_html=True

)



with z:


    st.markdown(

"""
<div class="card">
<h3>
 Data & Systèmes
</h3>
️ MySQL
<br>
 Pandas
<br>
 API
<br>
️ Architecture Logicielle
</div>
""",

unsafe_allow_html=True

)



# =========================================================
# SERGEBOT AI V9 PREMIUM
# =========================================================

st.markdown("""
<div class="section">
 Discutez avec SergeBot AI
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="scroll-arrow">
⬇
</div>
""", unsafe_allow_html=True)



st.markdown("""
<div class="sergebot-container">
<div class="sergebot-header">
<div class="sergebot-title">
<div class="robot-icon">
</div>
<div>
<h2>SergeBot AI</h2>
<p>Votre assistant IA personnel</p>
</div>
</div>
<div class="online">
 En ligne
</div>
</div>
<div class="typing-message">
 Posez-moi vos questions sur Serge, ses projets,
ses compétences ou ses services.
</div>
</div>
""", unsafe_allow_html=True)


# =========================================================
# QUESTIONS RAPIDES
# =========================================================

st.markdown("""
<div class="quick-title">
 Questions rapides
</div>
""", unsafe_allow_html=True)

questions = [

("‍ Qui est Serge ?",
"Qui est K. Dadjo M. Serge ?"),

(" Projets",
"Présente-moi tes projets."),

(" Services",
"Quels services proposes-tu ?"),

(" Technologies",
"Quelles technologies maîtrises-tu ?")

]

c1,c2,c3,c4 = st.columns(4)

for col,(label,prompt) in zip([c1,c2,c3,c4],questions):

    with col:

        if st.button(label,use_container_width=True):

            st.session_state.messages.append({

                "role":"user",

                "content":prompt

            })

            st.session_state.ask_ai=True

            st.rerun()


for msg in st.session_state.messages:

    if msg["role"] == "assistant":

        st.markdown(
            f"""
<div class="chat-message bot-message">
<div class="avatar"></div>
<div class="message-content">
<strong>SergeBot AI</strong>
<p>{msg["content"]}</p>
</div>
</div>
""",
            unsafe_allow_html=True,
        )

    else:

        st.markdown(
            f"""
<div class="chat-message user-message">
<div class="avatar"></div>
<div class="message-content">
<strong>Vous</strong>
<p>{msg["content"]}</p>
</div>
</div>
""",
            unsafe_allow_html=True,
        )



# =========================================================
# LA ZONE DE SAISIE RESTE EXACTEMENT LA MÊME
# =========================================================

question = st.chat_input(
    " Posez votre question à SergeBot AI..."
)




# =====================================================
# ENVOI QUESTION
# =====================================================


if question:


    st.session_state.messages.append(

        {

            "role":"user",

            "content":question

        }

    )


    st.session_state.ask_ai=True


    st.rerun()





# =====================================================
# REPONSE IA
# =====================================================


if st.session_state.get("ask_ai",False):


    st.session_state.ask_ai=False



    with st.spinner(

        " SergeBot réfléchit..."

    ):



        answer = ia.interroger_groq(

            st.session_state.messages

        )





    placeholder = st.empty()



    texte = ""



    for mot in answer.split():


        texte += mot + " "



        placeholder.markdown(

f"""
<div class="chat-message bot-message">
<div class="avatar">
</div>
<div class="message-content">
<strong>
SergeBot AI
</strong>
<p>
{texte}▌
</p>
</div>
</div>
""",

unsafe_allow_html=True

        )


        time.sleep(0.02)




    placeholder.empty()



    st.session_state.messages.append(

        {

            "role":"assistant",

            "content":answer

        }

    )


    st.rerun()





# =====================================================
# FOOTER HORIZONTAL
# =====================================================


st.markdown(

"""
<div class="footer">
<h3>
 SergeBot AI
</h3>
<div class="footer-line">
<span>
‍ K. Dadjo M. Serge
</span>
<span>
 AI Engineer
</span>
<span>
 Python
</span>
<span>
⚙️ C / C++
</span>
<span>
 PHP
</span>
<span>
️ MySQL
</span>
<span>
 LangChain
</span>
<span>
 Agents IA
</span>
<span>
 sergeokoffi11@gmail.com
</span>
<span>
 WhatsApp : +225 07 09 39 14 66
</span>
<span>
 Disponible pour projets IA & logiciels
</span>
</div>
<div class="copyright">
© 2026 SergeBot AI Portfolio
</div>
</div>
""",

unsafe_allow_html=True

)
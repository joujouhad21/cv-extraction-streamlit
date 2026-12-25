
import requests
import streamlit as st

st.set_page_config(
    page_title="Extraction de CV",
    page_icon="📄",
    layout="centered"
)


def call_api(path, **kwargs):
    url = st.secrets["API_URL"].rstrip("/") + path

    # Authentication + ngrok browser warning bypass
    headers = {
        "Authorization": f"Bearer {st.secrets['API_KEY']}",
        "ngrok-skip-browser-warning": "true"
    }

    try:
        res = requests.post(
            url,
            headers=headers,
            timeout=600,
            **kwargs
        )

    except requests.RequestException as e:
        st.error(f"Impossible de joindre l'API Kaggle : {e}")
        return None

    if res.status_code != 200:
        try:
            detail = res.json()["detail"]
        except (ValueError, KeyError):
            detail = "Vérifiez l'URL Ngrok et que le notebook tourne."

        st.error(f"Erreur {res.status_code} : {detail}")
        return None

    return res.json()


def show_list(title, items):
    st.subheader(title)

    if not items:
        st.caption("Aucune information trouvée.")

    elif isinstance(items, list) and all(
        isinstance(i, dict) for i in items
    ):
        st.table(items)

    elif isinstance(items, list):
        st.markdown("\n".join(f"- {i}" for i in items))

    else:
        st.write(items)


st.title("📄 Extraction d'informations de CV")
st.caption(
    "Mistral Nemo sur Kaggle · LangChain Output Parser · Streamlit"
)

source = st.radio(
    "Source du CV",
    ["Fichier PDF", "Texte"],
    horizontal=True
)

pdf, text = None, ""

if source == "Fichier PDF":
    pdf = st.file_uploader(
        "Téléversez un CV",
        type="pdf"
    )

else:
    text = st.text_area(
        "Collez le texte du CV",
        height=250
    )


if st.button("Lancer l'extraction", type="primary"):

    if pdf is None and not text.strip():
        st.warning("Ajoutez un PDF ou un texte.")

    else:
        st.session_state.pop("result", None)

        with st.spinner("Extraction en cours sur Kaggle..."):

            if pdf is not None:
                files = {
                    "file": (
                        pdf.name,
                        pdf.getvalue(),
                        "application/pdf"
                    )
                }

                result = call_api(
                    "/extract-pdf",
                    files=files
                )

            else:
                result = call_api(
                    "/extract-text",
                    json={"text": text}
                )

        if result is not None:
            st.session_state["result"] = result


result = st.session_state.get("result")

if result:
    st.divider()

    st.header(result.get("name") or "Candidat")

    col1, col2 = st.columns(2)

    col1.markdown(
        f"**Email**  \n{result.get('email') or '—'}"
    )

    col2.markdown(
        f"**Téléphone**  \n{result.get('phone') or '—'}"
    )

    show_list("Formation", result.get("education"))
    show_list("Compétences", result.get("skills"))
    show_list("Projets IA", result.get("projects"))
    show_list("Certifications", result.get("certifications"))
    show_list("Langues", result.get("languages"))

    with st.expander("Voir le JSON"):
        st.json(result)

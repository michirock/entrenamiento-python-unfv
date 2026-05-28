import streamlit as st
import csv
import os
from datetime import datetime
from questions import get_questions

st.set_page_config(page_title="Python UNFV", layout="centered", page_icon="🐍")

# Inicializar sesión (Agregamos la variable "usuario")
if "usuario" not in st.session_state:
    st.session_state.usuario = ""
if "current_question" not in st.session_state:
    st.session_state.current_question = 0
    st.session_state.score = 0
    st.session_state.questions_list = get_questions(15)
    st.session_state.answers = []

st.title("🐍 Python UNFV - Entrenamiento Rápido")
st.markdown("**¡Mejora tu programación en minutos progresivamente!**")

# ==========================================
# 1. PANTALLA DE INGRESO (Pedir Nombre)
# ==========================================
if st.session_state.usuario == "":
    st.info("👋 ¡Hola! Para registrar tu progreso, por favor ingresa tu nombre antes de empezar.")
    nombre_input = st.text_input("Tu Nombre y Apellido:")
    
    if st.button("🚀 Comenzar Entrenamiento", type="primary"):
        if nombre_input.strip() != "":
            st.session_state.usuario = nombre_input.strip()
            st.rerun()
        else:
            st.warning("Por favor, escribe tu nombre para continuar.")

# ==========================================
# 2. LÓGICA DEL CUESTIONARIO
# ==========================================
else:
    total = len(st.session_state.questions_list)

    # --- SI YA TERMINÓ TODAS LAS PREGUNTAS ---
    if st.session_state.current_question >= total:
        st.balloons()
        st.success(f"🎉 ¡Excelente trabajo, **{st.session_state.usuario}**! Has completado el entrenamiento.\n\n**Tu puntaje final: {st.session_state.score}/{total}**")
        
        # ==========================================
        # 3. ALMACENAMIENTO DE DATOS EN CSV
        # ==========================================
        archivo_csv = "resultados_alumnos.csv"
        
        # Guardamos los datos solo una vez al llegar a la pantalla final
        if "datos_guardados" not in st.session_state:
            # Verificamos si el archivo ya existe para no repetir los encabezados
            archivo_existe = os.path.isfile(archivo_csv)
            
            # Abrimos el archivo en modo 'a' (append/añadir)
            with open(archivo_csv, mode="a", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                
                # Si el archivo es nuevo, le creamos los encabezados
                if not archivo_existe:
                    writer.writerow(["Fecha y Hora", "Nombre del Alumno", "Puntaje", "Total Preguntas"])
                
                # Escribimos los resultados
                fecha_hoy = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                writer.writerow([fecha_hoy, st.session_state.usuario, st.session_state.score, total])
            
            # Marcamos que ya se guardó para que no se duplique si la página se recarga
            st.session_state.datos_guardados = True
        
        st.info(f"💾 Tus resultados se han guardado automáticamente. Puedes buscar el archivo **{archivo_csv}** en la carpeta de tu proyecto y abrirlo en Excel.")

        # --- RESUMEN DE RESPUESTAS ---
        st.subheader("📊 Resultados de tu evaluación:")
        for i, ans in enumerate(st.session_state.answers, 1):
            if ans["is_correct"]:
                st.success(f"**{i}. {ans['question']}**\n\n✅ Tu respuesta: **{ans['user']}**")
            else:
                st.error(f"**{i}. {ans['question']}**\n\n❌ Tu respuesta: **{ans['user']}** | Correcta: **{ans['correct']}**")
                st.info(f"💡 Pista para repasar: {ans['hint']}")
                
        if st.button("🔄 Volver a intentar", type="primary"):
            # Reiniciamos el test pero conservamos el nombre del usuario
            st.session_state.current_question = 0
            st.session_state.score = 0
            st.session_state.questions_list = get_questions(15)
            st.session_state.answers = []
            if "datos_guardados" in st.session_state:
                del st.session_state["datos_guardados"]
            st.rerun()

    # --- MIENTRAS EL CUESTIONARIO ESTÉ ACTIVO ---
    else:
        q_number = st.session_state.current_question + 1
        q = st.session_state.questions_list[st.session_state.current_question]

        # Barra de progreso
        st.progress(q_number / total)
        st.write(f"**Pregunta {q_number} de {total}** | 👤 Alumno: **{st.session_state.usuario}**")

        # Mostrar pregunta
        st.markdown(f"**{q['question']}**")
        if "code" in q:
            st.code(q["code"], language="python")

        user_answer = st.text_input("Tu respuesta:", key=f"q_{q['id']}")

        if st.button("➡️ Guardar respuesta y continuar", type="primary"):
            correct = str(user_answer).strip().lower() == str(q["answer"]).strip().lower()
            if correct:
                st.session_state.score += 1
            
            st.session_state.answers.append({
                "question": q['question'], 
                "user": user_answer, 
                "correct": q['answer'], 
                "is_correct": correct,
                "hint": q['hint']
            })
            
            st.session_state.current_question += 1
            st.rerun()

        if q_number < total:
            next_q = st.session_state.questions_list[q_number]
            with st.expander("🔎 Vista previa del siguiente tema"):
                st.caption("Prepárate para lo que viene...")
                st.markdown(f"**Concepto a repasar:** {next_q['concept']}")
                st.code(next_q['concept_example'], language="python")

# ==========================================
# MENÚ LATERAL (Sidebar)
# ==========================================
progreso_visual = 0
if st.session_state.usuario != "":
    progreso_visual = min(st.session_state.current_question + 1, 15)
    if st.session_state.current_question >= 15:
        progreso_visual = 15

st.sidebar.metric("Progreso", f"{progreso_visual}/15")

# Botón que borra todo para que otro usuario pueda hacer el test
if st.sidebar.button("🔄 Cambiar de Usuario", key="reiniciar_sidebar"):
    st.session_state.clear()
    st.rerun()
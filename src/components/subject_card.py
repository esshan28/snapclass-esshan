import streamlit as st


def subject_card(name, code, section, stats=None, footer_callback=None):

    with st.container(border=True):

        st.subheader(name)

        st.write(f"📘 Code: {code}")
        st.write(f"🏫 Section: {section}")

        if stats:
            cols = st.columns(len(stats))

            for col, stat in zip(cols, stats):
                icon, label, value = stat

                with col:
                    st.metric(
                        label=f"{icon} {label}",
                        value=value
                    )

        st.divider()

        if footer_callback:
            footer_callback()
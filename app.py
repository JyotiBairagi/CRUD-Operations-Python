"""
File Manager App
A simple Streamlit UI wrapping basic file CRUD operations
(create, read, update, delete) using pathlib.
"""

import streamlit as st
from pathlib import Path

# Folder where all files created/managed by this app will live.
# Keeps things safe and contained instead of touching random paths
# on whatever machine the app runs on.
BASE_DIR = Path("file_manager_data")
BASE_DIR.mkdir(exist_ok=True)


def get_path(filename: str) -> Path:
    """Resolve a filename to a path inside BASE_DIR only (no traversal)."""
    return BASE_DIR / Path(filename).name


st.set_page_config(page_title="File Manager", page_icon="📁", layout="centered")

st.title("📁 File Manager")
st.caption("Create, read, update, and delete text files — a simple Streamlit UI over Python's pathlib.")

tab_create, tab_read, tab_update, tab_delete, tab_browse = st.tabs(
    ["➕ Create", "📖 Read", "✏️ Update", "🗑️ Delete", "📂 Browse"]
)

# ---------------- CREATE ----------------
with tab_create:
    st.subheader("Create a new file")
    filename = st.text_input("File name", key="create_name", placeholder="example.txt")
    content = st.text_area("File content", key="create_content", height=150)

    if st.button("Create file", type="primary", key="create_btn"):
        if not filename.strip():
            st.warning("Please enter a file name.")
        else:
            path = get_path(filename)
            if path.exists():
                st.error(f"File '{path.name}' already exists.")
            else:
                try:
                    path.write_text(content)
                    st.success(f"File '{path.name}' created successfully!")
                except Exception as err:
                    st.error(f"An error occurred: {err}")

# ---------------- READ ----------------
with tab_read:
    st.subheader("Read a file")
    filename = st.text_input("File name", key="read_name", placeholder="example.txt")

    if st.button("Read file", key="read_btn"):
        if not filename.strip():
            st.warning("Please enter a file name.")
        else:
            path = get_path(filename)
            if not path.exists():
                st.error(f"File '{path.name}' does not exist.")
            else:
                try:
                    data = path.read_text()
                    st.success(f"Contents of '{path.name}':")
                    st.code(data or "(file is empty)")
                except Exception as err:
                    st.error(f"An error occurred: {err}")

# ---------------- UPDATE ----------------
with tab_update:
    st.subheader("Update a file")
    filename = st.text_input("File name", key="update_name", placeholder="example.txt")
    operation = st.radio(
        "Choose an operation",
        ["Rename", "Append content", "Overwrite content"],
        key="update_op",
    )

    path = get_path(filename) if filename.strip() else None

    if operation == "Rename":
        new_name = st.text_input("New file name", key="rename_to")
        if st.button("Rename", type="primary", key="rename_btn"):
            if not filename.strip() or not new_name.strip():
                st.warning("Please enter both the current and new file names.")
            elif not path.exists():
                st.error(f"File '{path.name}' does not exist.")
            else:
                new_path = get_path(new_name)
                if new_path.exists():
                    st.error(f"A file named '{new_path.name}' already exists.")
                else:
                    try:
                        path.rename(new_path)
                        st.success(f"Renamed '{path.name}' to '{new_path.name}' successfully!")
                    except Exception as err:
                        st.error(f"An error occurred: {err}")

    elif operation == "Append content":
        append_text = st.text_area("Content to append", key="append_content", height=100)
        if st.button("Append", type="primary", key="append_btn"):
            if not filename.strip():
                st.warning("Please enter a file name.")
            elif not path.exists():
                st.error(f"File '{path.name}' does not exist.")
            else:
                try:
                    with open(path, "a") as fs:
                        fs.write("\n" + append_text)
                    st.success(f"Content appended to '{path.name}' successfully!")
                except Exception as err:
                    st.error(f"An error occurred: {err}")

    elif operation == "Overwrite content":
        new_content = st.text_area("New content", key="overwrite_content", height=150)
        if st.button("Overwrite", type="primary", key="overwrite_btn"):
            if not filename.strip():
                st.warning("Please enter a file name.")
            elif not path.exists():
                st.error(f"File '{path.name}' does not exist.")
            else:
                try:
                    path.write_text(new_content)
                    st.success(f"'{path.name}' overwritten successfully!")
                except Exception as err:
                    st.error(f"An error occurred: {err}")

# ---------------- DELETE ----------------
with tab_delete:
    st.subheader("Delete a file")
    filename = st.text_input("File name", key="delete_name", placeholder="example.txt")

    if st.button("Delete file", type="primary", key="delete_btn"):
        if not filename.strip():
            st.warning("Please enter a file name.")
        else:
            path = get_path(filename)
            if not path.exists():
                st.error(f"File '{path.name}' does not exist.")
            else:
                try:
                    path.unlink()
                    st.success(f"File '{path.name}' deleted successfully!")
                except Exception as err:
                    st.error(f"An error occurred: {err}")

# ---------------- BROWSE ----------------
with tab_browse:
    st.subheader("Files currently managed")
    files = sorted(BASE_DIR.glob("*"))
    if not files:
        st.info("No files yet — create one from the Create tab.")
    else:
        for f in files:
            col1, col2 = st.columns([4, 1])
            with col1:
                st.write(f"📄 {f.name}")
            with col2:
                st.download_button(
                    "Download",
                    data=f.read_bytes(),
                    file_name=f.name,
                    key=f"download_{f.name}",
                )

st.divider()
st.caption("Built with Python (pathlib) + Streamlit.")
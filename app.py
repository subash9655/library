import streamlit as st

st.title("Library management")
st.write("Welcome to library")

if "library" not in st.session_state:
    st.session_state.library=[]

st.subheader("Book entering")
book=st.text_input("Enter book name")
status=st.checkbox("Book availability")

if st.button("Add book"):
    st.session_state.library.append([book,status])
    st.success("Successfully added")

st.subheader("List book")

if st.button("List the books"):

    for i in st.session_state.library:
        st.write(i[0],"-----",i[1])

    st.success("Listed all")

st.subheader("Return the book")

name=st.text_input("Enter the book name")
if st.button("Return the book"):
    for i in st.session_state.library:
        if name.lower()==i[0].lower() and i[1]==True:
            st.session_state.library.remove(i)
            st.success("Returned successfully")
            break
        else:
            st.error("No book in that name")
            break
    else:
        st.failed("No book available")



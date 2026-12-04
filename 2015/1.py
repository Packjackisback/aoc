n = 0
while True:
    st=input()
    if(st==""):
        break
    n += st.count("(")
    n -= st.count(")")
print(n)

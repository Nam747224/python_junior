import streamlit as st

with st.form(key = 'My form'):
    st.write('Ben trong cua form')
    submitted = st.form_submit_button('Submit')
    if submitted:
        st.write('Da nop thanh cong')

st.write('Ben ngoai cua form')

list_options = ['Green', 'Yellow', 'Red', 'Blue']

options = st.multiselect('Mau sac yeu thich cua ban?', list_options)

st.write('Cac lua chon cua ban la:')
for i in range(len(options)):
    st.write(options[i])

appetizer = ['Banh my nuong pho mai', 'sup hanh tay Phap', 'Salad caesar', 'Goi cuon', 'Banh my bo toi']

main = ['Pizza', 'Pad Thai', 'Steak', 'Moussaka', 'Paella']

dessert = ['Cheesecake', 'Tiramisu', 'Creme brulee', 'Panna cotta', 'Triffle']

with st.form('Thuc don yeu thich'):
    options1 = st.multiselect('Mon khai vi ua thich cua ban?', appetizer)
    options2 = st.multiselect('Mon chinh ua thich cua ban?', main)
    options3 = st.multiselect('Mon trang mieng ua thich cua ban?', dessert)
    submitted = st.form_submit_button('Submit')
    if submitted:
        st.write('Cac lua chon cua ban la')
        st.write('mon khai vi')
        if len(options1) == 0:
            st.write('Ban chua chon mon khai vi')
        else:
            for i in range(len(options1)):
                st.write(options1[i])

        st.write('Cac lua chon cua ban la')
        st.write('mon chinh')
        if len(options2) == 0:
            st.write('Ban chua chon mon chinh')
        else:
            for i in range(len(options2)):
                st.write(options2[i])

        st.write('Cac lua chon cua ban la')
        st.write('mon trang mieng')
        if len(options3) == 0:
            st.write('Ban chua chon mon trang mieng')
        else:
            for i in range(len(options3)):
                st.write(options3[i])    


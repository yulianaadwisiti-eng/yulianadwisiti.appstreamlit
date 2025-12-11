import streamlit as st

#halaman utama
st.title('Aplikasi Perhitungan Luas Bangun Datar')
st.header('ini buatan anak SI')

menu = st.sidebar.selectbox('pilih aplikasi',['luas persegi','luas segitiga','luas lingkaran','luas persegi panjang','luas trapesium','luas jajar genjang'])

if menu ==  'luas persegi':
    st.write('ini halaman untuk menghitung luas persegi')
    st.markdown(':blue[luas persegi]')
    st.image('https://www.doyanblog.com/wp-content/uploads/2023/05/rumus-luas-persegi-200x135.jpg', caption='gambar persegi')
    sisi = st.number_input('silahkan masukkan sisi', min_value=0)   
    if st.button('hitung'):
        luas = sisi * sisi
        st.write(f'luas persegi adalah {luas}')

if menu == 'luas segitiga':
     st.write('ini halaman untuk menghitung luas segitiga')
     st.markdown(':blue[luas segitiga]')
     st.image('https://i1.wp.com/saintif.com/wp-content/uploads/2020/07/Slide1-9.jpg?fit=1024%2C576&ssl=1', caption='gambar segitiga')
     alas = st.number_input('masukkan alas segitiga', min_value=0)
     tinggi = st.number_input('masukkan tinggi segitiga', min_value=0)
     if st.button('hitung'):
         luas = 0.5 *alas * tinggi
         st.write(f'luas segitiga adalah {luas}')

if menu == 'luas lingkaran':
    st.write('ini halaman untuk menghitung luas lingkaran')   
    st.markdown(':blue[luas lingkaran]')  
    st.image('https://www.nesabamedia.com/wp-content/uploads/2019/04/rumus-luas-lingkarang.png', caption='gambar lingkaran')
    jarijari = st.number_input  ('masukkan jarijari lingkaran', min_value=0)
    if st.button('hitung'):
        luas = math.pi * jarijari * jarijari
        st.write(f'luas lingkaran adalah {luas}')

if menu  == 'luas persegi panjang':
    st.write('ini halaman untuk menghitung luas persegi panjang')
    st.markdown(':blue[luas perssegi panjang]')
    st.image('https://cilacapklik.com/wp-content/uploads/2021/07/Cara-Menghitung-Luas-Persegi-Panjang_compress22.jpg', caption='gambar persegi panjang')
    panjang = st.number_input('masukkan panjang persegi panjang', min_value=0)
    lebar = st.number_input('masukkan lebar persegi panjang', min_value=0)
    if st.button('hitung'):
        luas = panjang * lebar
        st.write(f'luas persegi panjang adalah {luas}')

if menu == 'luas trapesium':
    st.write('ini halaman untuk menghitung luas trapesium')
    st.markdown(':blue[luas trapesium]')
    st.image('https://asset.kompas.com/data/photo/2021/02/27/603a6f6d963da.jpg', caption='gambar trapesium')
    alasatas = st.number_input('masukkan alas atas', min_value=0)
    alasbawah = st.number_input('masukkan alas bawah', min_value=0)
    tinggi = st.number_input('masukkan tinggi trapesium', min_value=0)
    if st.button('hitung'):
        luas = 0.5 * (alasatas + alasbawah) * tinggi
        st.write(f'luas trapesium adalah  {luas}')

if menu == 'luas jajar genjang':
    st.write('ini halaman untuk menghitung luas jajar genjang')
    st.markdown(':blue[luas jajar genjang]')
    st.image('https://www.doyanblog.com/wp-content/uploads/2023/06/rumus-luas-jajar-genjang.jpg', caption='gambar jajar genjang')
    alas = st.number_input('masukkan alas jajar genjang', min_value=0)
    tinggi = st.number_input('masukkann tinggi jajar genjang', min_value=0)
    if st.button('hitung'):
        luas = alas * tinggi
        st.write(f'luas jajar genjang adalah {luas}')
        
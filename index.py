import face_recognition

eu_image = face_recognition.load_image_file("foto1.jpeg")
eu2_image = face_recognition.load_image_file("foto2.jpeg")

eu_encoding = face_recognition.face_encodings(eu_image)[0]
eu2_encoding = face_recognition.face_encodings(eu2_image)[0]

result = face_recognition.compare_faces([eu_encoding], eu2_encoding)

if result[0] == True:
    print("As imagens são da mesma pessoa!")
else:
    print("As imagens não são da mesma pessoa!")
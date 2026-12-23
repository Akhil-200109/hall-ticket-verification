from flask import Flask, request, jsonify,render_template
from flask import Flask, render_template, request, redirect, url_for
import base64
import cv2
import pytesseract
import sqlite3
pytesseract.pytesseract.tesseract_cmd= r'C:\Program Files\Tesseract-OCR\tesseract.exe'
app = Flask(__name__)
import re

users = {
    'alice': 'password123',
    'bob': 'letmein',
    'charlie': 'abc123'
}


from facenet_pytorch import MTCNN, InceptionResnetV1
import torch
from torch.utils.data import DataLoader
from PIL import Image
mtcnn = torch.load("data1.pt")
resnet = torch.load("data3.pt")
saved_data = torch.load('data2.pt') # loading data.pt file


import sqlite3
def get_student_details(name_d):
    # Create a new connection to the SQLite database
    with sqlite3.connect("student.sqlite") as connection:
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM students WHERE name=?", (name_d,))
        details = cursor.fetchall()

    return details


def face_match(img_path, data_path): # img_path= location of photo, data_path= location of data.pt 
    # getting embedding matrix of the given img
    img = Image.open(img_path)
    face, prob = mtcnn(img, return_prob=True) # returns cropped face and probability
    emb = resnet(face.unsqueeze(0)).detach() # detech is to make required gradient false
    saved_data = torch.load('data2.pt') # loading data.pt file
    embedding_list = saved_data[0] # getting embedding data
    name_list = saved_data[1] # getting list of names
    dist_list = [] # list of matched distances, minimum distance is used to identify the person
    
    for idx, emb_db in enumerate(embedding_list):
        dist = torch.dist(emb, emb_db).item()
        dist_list.append(dist)
        
    idx_min = dist_list.index(min(dist_list))
    return (name_list[idx_min], min(dist_list))


# In-memory dictionary of users and their passwords
users = {
    'alice': 'password123',
    'bob': 'letmein',
    'charlie': 'abc123'
}

@app.route('/', methods=['GET'])
def home():
    
    
    return render_template('login.html')


@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']
    
    U = 0
    P = 0
    if username not in users:
        U = 1
    
    if password != users.get(username):
        P = 1
    
    if U == 1 or P == 1:
        return render_template('fail.html')
    
    return render_template('success.html')




@app.route('/predict', methods=['POST'])
def result():
    # Assuming the face_match function returns a tuple with (name, similarity_score)
    if request.method == 'POST':
        c=0
        image_data = request.files['file']
        image_data.save('final.jpg')
        
        # Set a threshold value for face similarity
        similarity_threshold = 0.40
        
        result = face_match('final.jpg', 'data2.pt')
        name_d = result[0]
        similarity_score = result[1]
        print(similarity_score)
        text = pytesseract.image_to_string(Image.open("final.jpg"))
        
        if similarity_score < similarity_threshold:
            c=1
        else:
            details = get_student_details(name_d)
            print(details)
            for detail in details:
                regno_d = detail[1]
                branch_d =  detail[2] 
                centre_d = detail[3]
            name_pattern = r'([A-Za-z]+(?:\s|-)?)+'
            regno_pattern = r'[A-Za-z0-9]+'
            center_pattern = r'Center-[A-Za-z0-9]+'
            branch_pattern = r'Branch-[A-Za-z0-9]+'

            # Extract the relevant information
            name = re.search(name_pattern, text).group()
            regno = re.search(regno_pattern, text).group()
            center = re.search(center_pattern, text).group()
            branch = re.search(branch_pattern, text).group()
            if(name !=  name_d and regno_d !=  regno and centre_d!=center and branch != branch_d):
                c=1



        if(c==1):
            return render_template('result2.html')
        else:
                   return render_template('result.html',status="REAL",name=name_d,regno=regno_d,branch=branch_d,centre=centre_d)

if __name__ == '__main__':
    app.run(debug=True)

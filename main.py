import cv2
import pytesseract
import sqlite3
pytesseract.pytesseract.tesseract_cmd= r'C:\Program Files\Tesseract-OCR\tesseract.exe'

from facenet_pytorch import MTCNN, InceptionResnetV1
import torch
from torch.utils.data import DataLoader
from PIL import Image
mtcnn = torch.load("data1.pt")
resnet = torch.load("data3.pt")
saved_data = torch.load('data2.pt') # loading data.pt file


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


image_path = "img2.jpeg"
result = face_match(image_path, 'data2.pt')

name = result[0]

if(name == "Other"):
    print("Fraud ! Face Not Matched ")

else:
    print("Face Matched")
    print(name)
    # img =cv2.imread(image_path)
    # text = pytesseract.image_to_string(img)
    # centre = text.split('\n')[12].upper()
    # name = text.split('\n')[16].upper()
    # regno = text.split('\n')[20].upper()
    # branch = text.split('\n')[24].upper()
    # year = text.split('\n')[28].upper()
    # centre = centre.lstrip()
    # name = name.lstrip()
    # name = name.replace(" ","")
    # regno = regno.lstrip()
    # branch = branch.lstrip()
    # year = year.lstrip()
    # print(centre)
    # print(name)
    # print(regno)
    # print(branch)
    # print(year)
  

    # # Connect to the database
    # conn = sqlite3.connect('final_db.sqlite')
    # cursor = conn.cursor()

    # # Check for the specific name and regno in the table
  
    # cursor.execute("SELECT COUNT(*) FROM students WHERE name=? AND regno=? AND branch=? AND year=? AND centre=?", (name, regno,branch,year,centre))

    # # Fetch the result and print it
    # count = cursor.fetchone()[0]
    # if count == 0:
    #     print(f'{name} with regno {regno} not found in the database.')
    # else:
    #     print(f'{name} with regno {regno} found in the database.')

    # # Commit the changes and close the connection
    # conn.commit()
    # conn.close()


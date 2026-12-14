# -*- coding: utf-8 -*-
"""
Created on Mon Dec 14 12:51:11 2026

@author: anush
"""

import random
letters=['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z','A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z']
numbers=['0','1','2','3','4','5','6','7','8','9']
symbols=['!','#','$','%','^','&','*','(',')','+']        
letter=int(input("How many letters you want to insert?:\n"))
number=int(input("How many numbers you want to insert?:\n"))
symbol=int(input("How many symbols you want to insert?:\n"))
password_list=[]
for i in range(1,letter+1):
    char = random.choice(letters)
    password_list.append(char)
for i in range(1,number+1):
    char=random.choice(numbers)
    password_list.append(char)
for i in range(1,symbol+1):
    char=random.choice(symbols)
    password_list.append(char)
print(password_list)
random.shuffle(password_list)
print(password_list)
password=""
for char in password_list:
    password+=char
print("Generated Password:",password)

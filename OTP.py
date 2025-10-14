import random
import tkinter as tk
from tkinter import scrolledtext

def encoding(Text):
    wholebinary = ""
    Key = ""
    Cipherbinary = ""
    CipherText = ""
    i = 0
    while i < len(Text):
        charbinary = bin(ord(Text[i]))[2:].zfill(8)
        wholebinary += charbinary
        i += 1
    j = 0
    while j < len(wholebinary):
        Key += random.choice(["0","1"])
        if wholebinary[j] == Key[j]:
            Cipherbinary += "0"
        else:
            Cipherbinary += "1"  
        j += 1
    n = 0     
    while n < len(Cipherbinary):
        chars = Cipherbinary[n:n+8]
        CipherText += chr(int(chars, 2))
        n += 8  
    return CipherText , Cipherbinary ,Key;              

def decoding(Cipherbinary , Key):
    Decryptedbinary = ""
    DecryptedText = ""
    k = 0
    while k < len(Cipherbinary):
        if Cipherbinary[k] == Key[k]:
            Decryptedbinary += "0"
        else:
            Decryptedbinary += "1"  
        k += 1
    m = 0
    while m < len(Decryptedbinary):
        chars = Decryptedbinary[m:m+8]
        DecryptedText += chr(int(chars, 2))
        m += 8    
    return DecryptedText;   

def encrypt_text():
    Text = input_text.get("1.0", tk.END).strip()
    if Text:
        a = encoding(Text)
        EncodedText = a[0]  
        DecodedText = decoding(a[1] , a[2])
        encoded_text.delete("1.0", tk.END)
        decoded_text.delete("1.0", tk.END)
        encoded_text.insert(tk.END, EncodedText)
        decoded_text.insert(tk.END, DecodedText)

root = tk.Tk()
root.title("OTP")

tk.Label(root, text="Enter Text:").pack()
input_text = scrolledtext.ScrolledText(root, height=10, width=100)
input_text.pack()

tk.Button(root, text="Encode & Decode", command=encrypt_text).pack(pady=10)

tk.Label(root, text="Encoded Text:").pack()
encoded_text = scrolledtext.ScrolledText(root, height=10, width=100)
encoded_text.pack()

tk.Label(root, text="Decoded Text:").pack()
decoded_text = scrolledtext.ScrolledText(root, height=10, width=100)
decoded_text.pack()

root.mainloop()
import random
import requests

import tkinter as tk
import tkinter.font as tk_font
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("APIKEY")

window = tk.Tk()
window.title('끝말잇기')
window.geometry("640x400+100+100")
window.resizable(False,False)



url = "https://stdict.korean.go.kr/api/search.do"

def but_ton():
    global dlatl
    global score
    warningtk.config(text='')
    player_word = enttk.get()
    if computer_turn(player_word,'exact'):
        if dlatl == ' ' or dlatl == player_word[0]:
            if player_word not in used_word:
                score += len(player_word)
                scoretk.config(text=f'score: {score}')
                used_word.append(player_word)
                usedtk.config(text=f'{used_word}')
                computer_words = computer_turn(player_word[-1],'start')
                if computer_words:
                    computer_word,definition = computer_words
                    computer_word = computer_word.replace('-','')
                    used_word.append(computer_word)
                    usedtk.config(text=f'{used_word}')
                    dlatl = computer_word[-1]
                    print(computer_word)
                    comtk.config(text=computer_word)
                    print(definition)
                    defitk.config(text=definition)
                else:
                    print('플레이어 승리')
                    print(f'score: {score}')
                    comtk.config(text='플래이어 승리')
            else:
                print('이미 사용된 단어입니다.')
                warningtk.config(text='이미 사용된 단어입니다.')
        else:
            print('시작하는 글자가 잘못 되었습니다.')
            warningtk.config(text='시작하는 글자가 잘못 되었습니다.')
    else:
        print('국어사전에 존재하지 않는 단어입니다.')
        warningtk.config(text='국어사전에 존재하지 않는 단어입니다.')
def checking_return(q): #단어가 존재하는지 확인
    checkingdict = {
        "key": api_key,
        "q": q,
        "req_type": "json",
        "advanced": "y",
        "method": 'exact',
        "num" : 100,
        "pos" : 1,
        "letter_s" : 2,
    }
    cj = requests.get(url, params=checkingdict)
    if not cj.json():
        return False
    return True
def computer_turn(word,method): #플래이어의 단어의 마지막 글자로 시작하는 단어 반환
    computerdict = {
        "key": api_key,
        "q": word,
        "req_type": "json",
        "advanced": "y",
        "method": method,
        "num" : 100,
        "pos" : 1,
        "letter_s" : 2,
    }
    cj = requests.get(url, params=computerdict)
    if not len(cj.json()):
        return False
    wanted = random.choice(cj.json().get('channel').get('item'))
    return [wanted.get('word'),wanted.get('sense').get('definition')]









used_word = []
score = 0
timer = 30
dlatl = ' '
entryFont = tk.font.Font(family='맑은 고딕',size=20)
defFont = tk.font.Font(family='맑은 고딕',size=10)
enttk = tk.Entry(window,justify='left',width=30,relief='solid',font=entryFont)
comtk = tk.Label(window,text='...',justify='left',width=20,height=3,relief='solid',font=entryFont)
defitk = tk.Label(window,text='',justify='left',wraplength=322,width=43,height=6,relief='solid',font=defFont)
usedtk = tk.Label(window,text=f'{used_word}',justify='left',wraplength=150,width=20,height=14,relief='solid',font=defFont)
scoretk = tk.Label(window,text=f'score: {score}',justify='left',width=15,height=3,relief='solid',font=defFont)
buttontk = tk.Button(window,width=45,text='입력',command=but_ton)
warningtk = tk.Label(window,text='',justify='left',font=defFont,wraplength=100,foreground='red')
enttk.place(x=95,y=300)
comtk.place(x=170,y=30)
defitk.place(x=170,y=165)
usedtk.place(x=485,y=30)
scoretk.place(x=10,y=30)
buttontk.place(x=160,y=360)
warningtk.place(x=20,y=100)
window.mainloop()

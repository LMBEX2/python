import random
import requests

from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("APIKEY")
url = "https://stdict.korean.go.kr/api/search.do"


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









uesd_word = []
score = 0
timer = 30
dlatl = ' '
while True:
    player_word = input('단어를 입력하세요:')
    if computer_turn(player_word,'exact'):
        if dlatl == ' ' or dlatl == player_word[0]:
            if player_word not in uesd_word:
                score += len(player_word)
                uesd_word.append(player_word)
                computer_words = computer_turn(player_word[-1],'start')
                if computer_words:
                    computer_word,definition = computer_words
                    uesd_word.append(computer_word)
                    dlatl = computer_word[-1]
                    print(computer_word)
                    print(definition)

                else:
                    print('플레이어 승리')
                    print(f'score: {score}')
                    break
            else:
                print('이미 사용된 단어입니다.')
        else:
            print('시작하는 글자가 잘못 되었습니다.')
    else:
        print('국어사전에 존재하지 않는 단어입니다.')

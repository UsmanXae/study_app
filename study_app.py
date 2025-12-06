import random
import re
from time import*
def register():
    username = input("Зарегистрируйте имя пользователя: ")
    password = input("Введите свой пароль: ")
    while(True):
        if (len(password) > 5 and password.isalnum() and password.isascii()):
            print("Пароль корректный")
            break
        else:
            print("Пароль должен содержать больше 5 символов, только латинские буквы и цифры!")
            password = input("Введите свой пароль заново: ")
    return {"username": username, "password": password}

def login(registered_users):
    while True:
        username = input("Введите имя пользователя: ")
        password = input("Введите свой пароль: ")
        if username == registered_users["username"] and password == registered_users["password"]:
            print("Вы вошли")
            break
        else:
            print("Неправильно введены пароль или имя пользователя")

def main():
    registered_users = None
    while True:
        choices = input("1 - Регистрация, 2 - Вход: ")
        if(choices == "1"):
            registered_users = register()
            print("Регистрация успешно завершена")
        elif(choices == "2"):
            if(registered_users is None):
                print("Нужно сначала зарегестрироваться")
            else:
                login(registered_users)
                break

main()
cards_choice = input("Выбор(Добавить карту, Случайная карта, Викторина, Стоп): ")
cards = []
answers = []
while(cards_choice != "Стоп"):
    if (cards_choice == "Добавить карту"):
        card = input("Введите карту: ")
        cards.append(card)
        answer = input("Ответ на карту: ")
        answers.append(answer)
    elif (cards_choice == "Случайная карта"):
        random_card = random.choice(cards)
        index = cards.index(random_card)
        print(random_card)
        playerAns = input("Введите ответ: ")
        if(playerAns == answers[index]):
            print("Верно ")
        else:
            print("Неверно")
    elif (cards_choice == "Викторина"):
        correct = 0
        indexes =list(range(len(cards)))
        random.shuffle(indexes)
        cardsSh = [cards[i] for i in indexes]
        answersSh = [answers[i] for i in indexes]
        for i in range(len(cardsSh)):
            card = cardsSh[i]
            correctAnswer = answersSh[i]
            print("Карточка: ",card)
            startTime = time()
            playerAns = input("Введите ответ: ")
            if(time() - startTime > 30):
                print("Время вышло, ответ не засчитан")
                continue
            elif (playerAns == str(correctAnswer)):
                print("Верно")
                correct+=1
            else:
                print("Неверно")
        print("Правильные ответы: ", correct)
    cards_choice = input("Выбор(Добавить карту, Случайная карта, Викторина, Стоп): ")

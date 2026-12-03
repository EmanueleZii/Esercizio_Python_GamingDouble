print("Benvenuti al GamingDouble")

n = int(input("Quanti account vuoi registrare oggi?"))

users = []

users_nick = []

for i in range(n):
    nickname = input("Nickname: {}".format(i+1))

    while nickname in users_nick:
        print("Accesso Negato. Nickname gia esistente")
        nickname = input("Nickname: {}".format(i+1))
    users_nick.append(nickname)

    eta = int(input("Eta: ".format(i+1)))
    gender = input("Gender: ".format(i+1).capitalize())

    new_user ={ "nickname": nickname, "eta": eta, "gender": gender }
    users.append(new_user)
    print("Nickname: {}".format(nickname))

print("Account creati e inserimento completato")
print("Hai inserito tutti questi account: {}".format(len(users)))

eta =[]
gender = []

for user in users:
    eta.append(user["eta"])
    gender.append(user["gender"])

print("l eta media dei account creati e {}".format(sum(eta)/len(users)))
print("l gender dei account creati e {}".format(gender.count("F")))


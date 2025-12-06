from itertools import count

from FUCK import Bozor
from FUCK import User

def manager():
    bozor = Bozor()

    while True:
        print("================")
        pro = input(
            "1.Sabzabotlar toplami \n 2.Mevalar toplami \n 3.Ichimliklar toplami \n 4.Shirinlikalr toplami \n 5.Savatingizni korish \n 6.Royxatdan otish \n 7.Chiqish \n 0.Admin bolimiga otish \n Tanlov>> ")

        if pro == '1':

            tyy = False
            for item in bozor.products:
                if item.type == "sabzavot":
                    print(f'Type:{item.type} | Tittle:{item.tittle} | price:{item.price} | Data:{item.data_end}')
                    tyy = True
                    while True:
                        kor = input("1.Savatga saqlash>> \n 2.Chiqish")

                        if kor == '1':
                            bozor.add_box()
                        else:
                            break
                    break
            if not tyy:
                print("<<UZR Soraymiz Bunday mahsulotlarimiz qolmapti (: >>")

        elif pro == '2':
            vc = False
            for item in bozor.products:
                if item.type == "meva":
                    print(f'Type:{item.type} | Tittle:{item.tittle} | Price:{item.price} | Data:{item.data_end} | Amount:{item.amount}')
                    vc = True
                    while True:
                        kor = input("1.Savatga saqlash>> \n 2.Chiqish")

                        if kor == '1':
                            bozor.add_box()
                        else:
                            break
                    break
            if not vc:
                print("<<UZR Soraymiz Bunday mahsulotlarimiz qolmapti (: >>")

        elif pro == '3':
            cv = False
            for item in bozor.products:
                if item.type == 'ichimlik':
                    print(f'Type:{item.type} | Tittle:{item.tittle} | Price:{item.price} | Data:{item.data_end}')
                    cv = True
                    while True:
                        kor = input("1.Savatga saqlash>> \n 2.Chiqish")

                        if kor == '1':
                            bozor.add_box()
                        else:
                            break
                    break
            if not cv:
                print("<<UZR Soraymiz Bunday mahsulotlarimiz qolmapti (: >>")
        elif pro == "4":
            sh = False
            for item in bozor.products:
                if item.type == 'shirinlik':
                    print(f'Type:{item.type} | Tittle:{item.tittle} | Price:{item.price} | Data:{item.data_end}')
                    sh = True
                    while True:
                        kor = input("1.Savatga saqlash>> \n 2.Chiqish")

                        if kor == '1':
                            bozor.add_box()
                        else:
                            break
                    break
            if not sh:
                print("<<UZR Soraymiz Bunday mahsulotlarimiz qolmapti (: >>")
        elif pro == '5':
            if not bozor.savat:
                print("<<<Savat bosh>>>")
                continue

            bozor.view_box()
            cash = input("Hisoblaymizmi? (: ")
            if cash.lower() == 'ha':
                jami = 0
                for item in bozor.savat:
                    jami += item.price * item.sht
                print(f"Siz jami bolib {jami} so'm tolov qilishingiz kerak ")

                user = input("Siz bizga a'zo bolgan bolsangiz seria raqamingizni kriting, azo bolmagan bolsangiz 0 raqamini bosing: ")
                ser = False
                if user == '0':
                    print(f"Siz jami bolib {jami} so'm tolov qilishingiz kerak ")
                    tolov = int(input('Tolov>> '))
                    if tolov < jami:
                        print("Mablag'ingiz yetarli emas ):")
                    else:
                        bozor.balance += tolov
                        bozor.savat.clear()
                        print("Xayr salomat boling (:")
                    continue
                else:
                    for item in bozor.users:
                        if item.seria == user:
                            ser = True
                            skidka = jami//2
                            print(f"Siz endi jami bolib {skidka} so'm tolov qilsangiz yetarli (:")
                            tolov = int(input('Tolov>> '))
                            if tolov < skidka:
                                print("Mablag'ingiz yetarli emas ):")
                            else:
                                bozor.balance += tolov
                                bozor.savat.clear()
                                print("Xayr salomat boling (:")
                            continue
                    if not ser:
                        azo = input("Afsuski bunday seria topilmadi")

            else:
                print("Unday bolsa xaridingizni davom ettiring (:")

        elif pro == '6':
            bozor.add_user()
            print("Siz royxatdan otdingiz va biznig aksyimizni qolga kritdingiz (:")

        elif pro == '7':
            break

        elif pro == '0':
            admin = User('admin', 19, '1234')
            passworr = 1234

            username = input("Username: ")
            password = int(input("Password: "))

            if username != admin.name or password != passworr:
                print("User yoki password kritishda xatolik bor>>")
                continue

            while True:

                cod = input("1.Mahsulot qoshish \n 2.Mahsulotlarni korish \n 3.User qoshish \n 4.Userlarni korish \n 5.Balance \n 0.Chiqish")

                if cod == '1':
                    bozor.add_product()
                elif cod == '2':
                    print("================")
                    pro = input("1.Sabzabotlar toplami \n 2.Mevalar toplami \n 3.Ichimliklar toplami \n 4.Shirinlikalr toplami \n Tanlov>> ")

                    if pro == '1':

                        tyy = False
                        for item in bozor.products:
                            count = 0
                            if item.type == "sabzavot":
                                count += 1
                                print(f'{count}) Type:{item.type} | Tittle:{item.tittle} | price:{item.price} | Data:{item.data_end}')
                                tyy = True
                                continue
                        if not tyy:
                            print("fhfhf")

                    elif pro == '2':
                        vc = False
                        for item in bozor.products:
                            if item.type == "meva":
                                print(f'Type:{item.type} | Tittle:{item.tittle} | Price:{item.price} | Data:{item.data_end}')
                                vc = True
                                continue
                        if not vc:
                            print("sd")

                    elif pro == '3':
                        cv = False
                        for item in bozor.products:
                            if item.type == 'ichimlik':
                                print(f'Type:{item.type} | Tittle:{item.tittle} | Price:{item.price} | Data:{item.data_end}')
                                cv = True
                                continue
                        if not cv:
                            print("fds")
                    elif pro == "4":
                        sh = False
                        for item in bozor.products:
                            if item.type == 'shirinlik':
                                print(f'Type:{item.type} | Tittle:{item.tittle} | Price:{item.price} | Data:{item.data_end}')
                                sh = True
                                continue
                        if not sh:
                            print("fd")

                elif cod == '3':

                    bozor.add_user()
                elif cod == '4':
                    bozor.view_users()
                elif cod == '5':
                    print(f'Kompaniya balansi {bozor.balance} uzs')

                else:
                    break


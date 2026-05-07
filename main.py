#استدعاء مكتبه json
import json
#تحميل الموسوعه من الجهاز ان وجد
try:
    #قراءه ملف باسم file
    with open("words.json", "r") as file:
        #يستدعيه ويضعه في الموسوعه اذا وجد
        word_dictionary = json.load(file)
#في حال عدم وجوده
except:
    word_dictionary = {}

#داله حفظ المموسوعه
def save_dictionary():
    #كتابه في ملف باسم file
    with open("words.json", "w") as file:
        json.dump(word_dictionary, file)


#داله اضافه كلمه
def addWord():
    #لوب اضافه الكلمات
    while True:
        word = input('type the word you want to add: ')
        #في حال كتابه ارقام ليس حروف
        if word.isdigit() :
            print('sorry, that is an invalid word.')
        #في حال كانت الكلمه اصغر من 3 حروف تصنف صغيره
        elif len(word)<=3:
            print('your word falls under the category of short words.')
            word_dictionary[word] = "short word"
            save_dictionary()
        #في حال كانت الكلمه بين 3 و 6 حروف تصنف متوسطه
        elif len(word)>3 and len(word)<=6:
            print('your word falls under the category of medium words.')
            word_dictionary[word] = "medium word"
            save_dictionary()
        #في حال كانت الكلمه اكبر من 6 حروف تصنف كبيره
        elif len(word)>6 :
            print('your word falls under the category of long words.')
            word_dictionary[word] = "long word"
            save_dictionary()
        #لوب سوال اضافه كلمه اخرى
        while True:
            continueQ = input('Do you want to add another word? y/n')
            if continueQ == 'y':
                #كسر لوب اضافه كلمه اخرى
                break
            elif continueQ == 'n':
                #الخروج من الداله بشكل كامل
                return
            else:
                print('invalid enter, please type y or n only.')



#البرنامج نفسه
print('welcome to your word dictionary')
#لوب البرنامج الرئيسي
while True:
    firstQ = input('Do you want to add word or see your dictionary? ')
    # في حال اختيار add يستخدم الداله addword
    if firstQ == 'add' :
        addWord()
    #في حال اختيار see يطبع الدبكشنري
    elif firstQ == 'see' :
        print(word_dictionary)
    #في حال كتابته اي شي ثاني
    else :
        print('sorry, your enter is invalid please try again whit type (add) or (see)')
    #لوب سوال استخدام الموسوعه مره اخرى
    while True:
        final_continueQ = input('Do you want to use your word dictionary again? y/n')
        #في حال اختيار y يكسر اللوب ويرجع لبدايه البرنامج
        if final_continueQ == 'y' :
            break
        #في حال اختيار n ينهي البرنامج
        elif final_continueQ == 'n':
            exit()
        #في حال كتابه شيء اخر
        else:
            print('invalid enter, please type y or n only.')
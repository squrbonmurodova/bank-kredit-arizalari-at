
def calculate_scoring(income, expenses):

    if income <= 0 or expenses < 0:
        return "Noto'g'ri ma'lumot"

    balance = income - expenses

    if balance >= 5000000:
        return "Kredit olish imkoniyati yuqori"

    elif balance >= 2000000:
        return "Qo'shimcha tekshiruv talab qilinadi"

    else:
        return "Kredit olish imkoniyati past"


print(calculate_scoring(10000000, 3000000))

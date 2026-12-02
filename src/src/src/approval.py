
def approve_credit(score):

    if score == "Kredit olish imkoniyati yuqori":
        return "Kredit tasdiqlandi"

    return "Kredit tasdiqlanmadi"


print(approve_credit("Kredit olish imkoniyati yuqori"))

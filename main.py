# -----------------------------------------------------------------------------------
# -- 💣 Défi Python Niveau HARD
# -- Consigne :  
# -- Corrige le programme ci‑dessous.
# -- Il contient beaucoup d’erreurs (syntaxe, logique, variables, types, indentation).
# -- Le programme est censé :
# -- demander les notes d’une classe
# -- calculer la moyenne
# -- afficher la meilleure note
# -- afficher les notes triées
# -- enregistrer tout dans un fichier result.txt
# -----------------------------------------------------------------------------------

#Test

# def get_notes():
#     notes = []
#     n = input("Combien d'eleves ? ")
#     for i in range(n):
#         note = float(input("Note de l'eleve " + i + " : ")) 
#         notes.append(note)
#     return note

# def calc_moyenne(list_notes):
#     total = 0
#     for n in list_notes: #ici le erreur c'est letters S
#         total = total + notes
#     moyenne = total / len(list_notes)
#     return moyenne # ici le erreur est ecrit moyenes et le nome de varibles moyenne

# def best_note(notes):
#     best = 0
#     for n in notes:
#         if n > best:
#             best = notes
#     return n

# def sort_notes(note): 
#  print(sorted(note)) #ici le erreur c'est just une espace et le parmters

# notes = get_notes()
# moy = calc_moyenne(notes)
# print("Moyenne de la classe est:", calc_moyenne()) #ici le erreur c'est ecrit moyennes et le nom de function calc_moyenne

# bn = best_note(notes)
# print("Meilleure note:", notes)

# sort_notes(notes)

# with open("result.txt", "w") as f:
#     f.write("Notes : " + notes + "\n")
#     f.write("Moyenne : " + moy + "\n")
#     f.write("Meilleure note : " + bn)


def get_notes():
    notes = []
    n = int(input("Combien d'eleves ? "))
    for i in range(n):
        note = float(input(f"Note de l'eleve {i+1} : "))
        notes.append(note)
    return notes

def calc_moyenne(list_notes):
    total = 0
    for n in list_notes:
        total += n
    moyenne = total / len(list_notes)
    return moyenne

def best_note(notes):
    best = 0
    for n in notes:
        if n > best:
            best = n
    return best

def sort_notes(notes):
    print(sorted(notes))

notes = get_notes()
moy = calc_moyenne(notes)
print("Moyenne de la classe est:", moy)

bn = best_note(notes)
print("Meilleure note:", bn)

sort_notes(notes)

with open("result.txt", "w") as f:
    f.write("Notes : " + ", ".join(str(n) for n in notes) + "\n")
    f.write("Moyenne : " + str(moy) + "\n")
    f.write("Meilleure note : " + str(bn))

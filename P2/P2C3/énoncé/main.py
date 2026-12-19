# Ecrivez votre code ici
## Calcul salaire mensuel
def salire_mensuel(salaire_annuel):
  salaire = salaire_annuel / 12
  return salaire

## Calcul salaire hebdomadaire
def salire_hebdomadaire(salaire_mensuel):
  salaire = salaire_mensuel / 4
  return salaire

## Calcul salaire horaire
def salire_horaire(salaire_hebdomadaire, heures_travaillees):
  salaire = salaire_hebdomadaire / heures_travaillees
  return salaire

## Saisie du salaire Annuel et le nombre heures trasvaillee par semaine
salaire_annuel = input("entrer le salaire annuel :  ")
salaire_annuel = float(salaire_annuel)

nombre_heures_travaillees = input("entrer le nombre heures trasvaillee par semaine :  ")
nombre_heures_travaillees = float(nombre_heures_travaillees)

salire_mensuel = salire_mensuel(salaire_annuel)
salire_hebdomadaire = salire_hebdomadaire(salaire_mensuel)
salire_horaire = salire_horaire(salaire_hebdomadaire, heures_travaillees)

print(f"Votre salaire est de {salire_horaire} Dinar Algerien")

prenom="Aissatou"
formation="cybersecurite"
prix = [15000, 25000, 12000]
total=0
for p in prix:
    total=total+p
    if total>=50000:
        print ("remise appliquee")
        total=total-5000
    else:
        print("pas de remise applique")
    print("montant final a payer", total, "GNF")
print("Bonjour", prenom)
print("Ma formation:", formation )

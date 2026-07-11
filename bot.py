def get_response(choice):

    choice = choice.strip()

    if choice == "1":
        return "📝 Inscription : consultez le lien suivant: https://www.youtube.com/watch?v=6ow4EgfLGXE 📄 Documents nécessaires : CINE, photo, relevés de notes, Bac ou diplôme"

    elif choice == "2":
        return "⏰ Horaires : ouvert du lundi au samedi de 08h30 à 18h30"

    elif choice == "3":
        return "📞 Contact : +212 (05) 243-44093 | dgs.isim@gmail.com"

    elif choice == "4":
        return """🎓 Formations :
- Technicien en Electricité de Maintenance Industrielle
- Technicien en Réparation des Engins à Moteur (Option Automobile)
- Technicien en Froid Commercial et Climatisation
- Technicien spécialisé en Diagnostic et Electronique Embarquée"""

    elif choice == "5":
        return """💰 Tarifs :
- Technicien Spécialisé : 950 DH
- Technicien : 800 DH
- Qualification : 550 DH
- Spécialisation : 400 DH
- Bac Pro : 200 DH à 600 DH"""

    else:
        return "❌ Veuillez choisir un numéro entre 1 et 5"
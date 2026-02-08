SYSTÈME DE DÉTECTION ET SEGMENTATION DE BOUCHON – VISION INDUSTRIELLE
===================================================================

1. OBJECTIF DU PROJET
--------------------
Ce programme permet la détection automatique et la segmentation d’un bouchon circulaire
sur un produit à l’aide d’une caméra en temps réel.
Il est destiné aux applications de contrôle qualité sur ligne de production.

Le système signale également si le bouchon est présent (OK) ou absent/défectueux (NOK).

2. DESCRIPTION GÉNÉRALE
----------------------
- Acquisition vidéo depuis une caméra (webcam ou industrielle)
- Prétraitement de l’image : niveaux de gris + réduction du bruit
- Segmentation du bouchon via seuillage et traitement morphologique
- Détection de forme circulaire (HoughCircles)
- Affichage visuel :
  - Cercle vert autour du bouchon
  - Texte "BOUCHON OK" ou "BOUCHON MANQUANT (NOK)"
- Affichage du masque de segmentation pour visualiser l’objet pixel par pixel

3. FONCTIONNALITÉS
------------------
- Détection du bouchon en temps réel
- Segmentation précise (masque binaire)
- Nettoyage du masque pour réduire le bruit
- Indication visuelle OK / NOK
- Arrêt sécurisé via la touche 'q'

4. ENVIRONNEMENT TECHNIQUE
--------------------------
Langage :
- Python 3.x

Bibliothèques :
- OpenCV (cv2)
- NumPy

Matériel :
- Webcam ou caméra industrielle USB
- Éclairage stable recommandé

5. INSTALLATION
---------------
Installer les dépendances nécessaires :

pip install opencv-python numpy

6. UTILISATION
--------------
1. Connecter la caméra au système
2. Lancer le script Python
3. Positionner le produit devant la caméra
4. Observer le flux vidéo :
   - Cercle vert = bouchon détecté
   - Masque de segmentation affiché
   - Texte OK/NOK affiché
5. Appuyer sur 'q' pour quitter le programme

7. PARAMÈTRES CRITIQUES
-----------------------
- minRadius / maxRadius : diamètre du bouchon
- param1 / param2 : sensibilité de la détection
- Seuil de seuillage : adapter selon l’éclairage
- Bon éclairage : améliore la précision

8. LIMITATIONS
--------------
- Sensible aux variations de luminosité et contraste
- Moins efficace si bouchon non circulaire ou mal positionné

9. STATUT DU PROJET
--------------------
Prototype fonctionnel avec segmentation et logique OK/NOK, prêt pour tests en environnement industriel.

-------------------

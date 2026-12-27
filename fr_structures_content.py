# Content for the FR Structures deck: one note per structure, 4 rotating
# examples each ("English | French"). Used by build_fr_structures.py.
#
# C(section, level, structure, hint, notes, examples)

CARDS = []


def C(section, level, structure, hint, notes, examples):
    assert len(examples) == 4, structure
    for en, fr in examples:
        assert "|" not in en and "|" not in fr, structure
    CARDS.append(dict(section=section, level=level, structure=structure,
                      hint=hint, notes=notes, examples=examples))


# ===== 1. Nouns & determiners =====
S = "determiners"

C(S, "A1", "Adjective agreement + irregular feminines", "[adjective agreement]",
  "Adjectives agree in gender and number with the noun. Irregular feminines: beau → belle, vieux → vieille, nouveau → nouvelle, blanc → blanche, long → longue, gentil → gentille, heureux → heureuse, neuf → neuve.",
  [("My grandmother is very kind.", "Ma grand-mère est très gentille."),
   ("She has white shoes.", "Elle a des chaussures blanches."),
   ("The streets here are long and narrow.", "Les rues ici sont longues et étroites."),
   ("The two women are happy.", "Les deux femmes sont heureuses.")])

C(S, "A1", "Adjective position (before vs after the noun)", "[adjective position]",
  "Most adjectives follow the noun (une voiture rouge). Short common ones of Beauty, Age, Goodness and Size go before: beau, joli, jeune, vieux, nouveau, bon, mauvais, petit, grand, gros. They combine: une petite maison rouge.",
  [("We have a small red house.", "On a une petite maison rouge."),
   ("It's a good French restaurant.", "C'est un bon restaurant français."),
   ("He bought a new black car.", "Il a acheté une nouvelle voiture noire."),
   ("She's a young American actress.", "C'est une jeune actrice américaine.")])

C(S, "A1", "Forms before a vowel: cet, bel, nouvel, vieil, mon amie", "[before a vowel sound]",
  "Before a masculine noun starting with a vowel or silent h: ce → cet, beau → bel, nouveau → nouvel, vieux → vieil. Before a feminine noun starting with a vowel: ma/ta/sa → mon/ton/son (mon amie).",
  [("This hotel is too expensive.", "Cet hôtel est trop cher."),
   ("It's a beautiful apartment.", "C'est un bel appartement."),
   ("My (female) friend lives in Lyon.", "Mon amie habite à Lyon."),
   ("He's an old friend.", "C'est un vieil ami.")])

C(S, "A1", "Possessives agree with the thing owned (son/sa/ses)", "[possessive: his / her]",
  "son/sa/ses agree with the possessed noun, not the owner: his car = sa voiture, her brother = son frère. French makes no his/her distinction.",
  [("Paul is looking for his keys.", "Paul cherche ses clés."),
   ("Marie called her brother.", "Marie a appelé son frère."),
   ("Thomas loves his mother a lot.", "Thomas aime beaucoup sa mère."),
   ("She forgot her book.", "Elle a oublié son livre.")])

C(S, "A1", "Definite article for general statements and likes", "[article: general statement]",
  "For likes, dislikes and general truths, French uses le/la/les where English uses no article: I love coffee = J'adore le café. This stays after a negated aimer: je n'aime pas les légumes.",
  [("I love coffee, but I hate tea.", "J'adore le café, mais je déteste le thé."),
   ("Cats are independent.", "Les chats sont indépendants."),
   ("Money doesn't buy happiness.", "L'argent ne fait pas le bonheur."),
   ("My son doesn't like vegetables.", "Mon fils n'aime pas les légumes.")])

C(S, "A1", "Partitive du / de la / de l' / des", "[article: unspecified amount]",
  "For an unspecified amount of something uncountable: du / de la / de l'. Plural: des. English often says 'some' or nothing at all.",
  [("I'm drinking water.", "Je bois de l'eau."),
   ("Can you buy bread and milk?", "Tu peux acheter du pain et du lait ?"),
   ("You need patience for this job.", "Il faut de la patience pour ce travail."),
   ("He eats pasta every night.", "Il mange des pâtes tous les soirs.")])

C(S, "A1", "de after a negative (pas de)", "[article after negation]",
  "After a negation, un/une/du/de la/des become de (d'): je n'ai pas de voiture. Exception: with être the article stays: ce n'est pas un problème.",
  [("I don't have a car.", "Je n'ai pas de voiture."),
   ("There's no more bread.", "Il n'y a plus de pain."),
   ("He doesn't drink coffee.", "Il ne boit pas de café."),
   ("It's not a problem.", "Ce n'est pas un problème.")])

C(S, "A1", "de after quantities (beaucoup de, un verre de)", "[quantity + noun]",
  "After expressions of quantity, use de/d' alone, with no article: beaucoup de, trop de, assez de, peu de, un kilo de, un verre de.",
  [("There are a lot of people here.", "Il y a beaucoup de monde ici."),
   ("Can I have a glass of water?", "Je peux avoir un verre d'eau ?"),
   ("You put too much sugar in it.", "Tu as mis trop de sucre."),
   ("I don't have enough time.", "Je n'ai pas assez de temps.")])

C(S, "A1", "No article for professions after être", "[profession]",
  "il/elle est + profession takes no article: Elle est médecin. With c'est you need one: C'est une médecin. Once you add an adjective, use c'est un(e): C'est un très bon prof.",
  [("My brother is a nurse.", "Mon frère est infirmier."),
   ("She's a lawyer.", "Elle est avocate."),
   ("He's a very good teacher.", "C'est un très bon prof."),
   ("I'm a student.", "Je suis étudiant.")])

C(S, "A1", "Contractions au / aux / du / des", "[à / de + article]",
  "à + le = au, à + les = aux, de + le = du, de + les = des. à la, à l', de la, de l' don't contract.",
  [("We're going to the movies tonight.", "On va au cinéma ce soir."),
   ("I'm talking to the kids.", "Je parle aux enfants."),
   ("She's coming back from the market.", "Elle revient du marché."),
   ("That's the price of the tickets.", "C'est le prix des billets.")])

C(S, "A1", "le lundi (every Monday) vs lundi (this Monday)", "[day: habit or one-off?]",
  "le lundi = on Mondays, every Monday. lundi = this (or next) Monday. Same with le matin, le soir, le week-end.",
  [("I play tennis on Mondays.", "Je joue au tennis le lundi."),
   ("See you Monday!", "À lundi !"),
   ("The museum is closed on Tuesdays.", "Le musée est fermé le mardi."),
   ("We're leaving on Friday.", "On part vendredi.")])

# ===== 2. Pronouns =====
S = "pronouns"

C(S, "A1", "on = we", "[we, as spoken]",
  "In speech, on replaces nous, with a 3rd person singular verb. Adjectives and participles may agree with the real people: on est fatigués.",
  [("Shall we go?", "On y va ?"),
   ("We're eating at my place tonight.", "On mange chez moi ce soir."),
   ("We saw each other yesterday.", "On s'est vus hier."),
   ("We're tired.", "On est fatigués.")])

C(S, "A1", "Stressed pronouns (moi, toi, lui, eux…)", "[stressed pronoun]",
  "moi, toi, lui, elle, nous, vous, eux, elles: after prepositions (avec moi), alone (Moi aussi), after c'est (c'est lui) and for emphasis (Moi, je…).",
  [("I'm hungry. — Me too!", "J'ai faim. — Moi aussi !"),
   ("Come with me.", "Viens avec moi."),
   ("Who's that? — It's him.", "C'est qui ? — C'est lui."),
   ("This is for them.", "C'est pour eux.")])

C(S, "A1", "Direct object pronouns le / la / les", "[direct object pronoun]",
  "le/la/les (l' before a vowel) replace a direct object and go before the verb: je la connais. The gender follows the noun replaced.",
  [("Do you know Sophie? — Yes, I know her.", "Tu connais Sophie ? — Oui, je la connais."),
   ("Where's my phone? I can't find it.", "Où est mon téléphone ? Je ne le trouve pas."),
   ("I'm buying these shoes. I love them.", "J'achète ces chaussures. Je les adore."),
   ("The door? I'm closing it.", "La porte ? Je la ferme.")])

C(S, "A2", "Indirect object pronouns lui / leur", "[indirect object pronoun]",
  "Verbs taking à + person (parler à, dire à, téléphoner à, offrir à, répondre à) use lui (him/her) and leur (them), not le/la/les.",
  [("I'm talking to him.", "Je lui parle."),
   ("She calls them every week.", "Elle leur téléphone toutes les semaines."),
   ("What are you giving her for her birthday?", "Qu'est-ce que tu lui offres pour son anniversaire ?"),
   ("I answer them right away.", "Je leur réponds tout de suite.")])

C(S, "A2", "Pronoun position with an infinitive and the passé composé", "[pronoun position]",
  "With verb + infinitive, the pronoun goes before the infinitive: je vais le faire. In the passé composé, before the auxiliary: je l'ai vu, je ne l'ai pas vu.",
  [("I'm going to do it tomorrow.", "Je vais le faire demain."),
   ("I want to talk to her.", "Je veux lui parler."),
   ("I saw them yesterday.", "Je les ai vus hier."),
   ("I haven't read it yet.", "Je ne l'ai pas encore lu.")])

C(S, "A2", "y = there (a place)", "[pronoun for a place]",
  "y replaces a place introduced by à, en, dans, chez, sur…: Je vais à Paris → J'y vais. It goes before the verb (or the auxiliary).",
  [("I'm going there tomorrow.", "J'y vais demain."),
   ("Japan? I've never been there.", "Le Japon ? Je n'y suis jamais allé."),
   ("Is she at home? — Yes, she's there.", "Elle est chez elle ? — Oui, elle y est."),
   ("Let's go!", "Allons-y !")])

C(S, "A2", "y = à + thing (not people)", "[pronoun: à + thing]",
  "y replaces à + a thing or idea: penser à, s'habituer à, s'intéresser à, réfléchir à. For people, use à + stressed pronoun: je pense à elle.",
  [("Your offer? I'm thinking about it.", "Ton offre ? J'y pense."),
   ("Winter in Paris? I'm getting used to it.", "L'hiver à Paris ? Je m'y habitue."),
   ("Politics? He's not interested in it at all.", "La politique ? Il ne s'y intéresse pas du tout."),
   ("I'm thinking of her.", "Je pense à elle.")])

C(S, "A2", "en = de + thing", "[pronoun: de + thing]",
  "en replaces de + a thing: avoir besoin de, parler de, avoir envie de, revenir de. It goes before the verb.",
  [("Your car? I need it tomorrow.", "Ta voiture ? J'en ai besoin demain."),
   ("We'll talk about it later.", "On en parle plus tard."),
   ("Some cake? — No thanks, I don't feel like it.", "Du gâteau ? — Non merci, je n'en ai pas envie."),
   ("The market? She's just coming back from it.", "Le marché ? Elle en revient.")])

C(S, "A2", "en with quantities (j'en ai deux)", "[pronoun with a quantity]",
  "en replaces a noun after a number or quantity, and the number stays: J'ai deux frères → J'en ai deux. It also replaces du/de la/des + noun.",
  [("How many kids do you have? — I have three.", "Tu as combien d'enfants ? — J'en ai trois."),
   ("Do you want some coffee? — Yes, I'd love some.", "Tu veux du café ? — Oui, j'en veux bien."),
   ("Tourists? There are lots of them.", "Des touristes ? Il y en a beaucoup."),
   ("Apples? I bought a kilo.", "Des pommes ? J'en ai acheté un kilo.")])

C(S, "A2", "Pronouns with the imperative", "[pronoun with a command]",
  "Affirmative command: pronoun after the verb with a hyphen, and me → moi: Donne-le-moi. Vas-y (keeps the s). Negative: normal order before the verb: Ne le fais pas.",
  [("Give it to me!", "Donne-le-moi !"),
   ("Go on, go ahead!", "Vas-y !"),
   ("Don't do it!", "Ne le fais pas !"),
   ("Call me tonight.", "Appelle-moi ce soir.")])

C(S, "B1", "Order of two object pronouns", "[two pronouns]",
  "Order: me/te/se/nous/vous → le/la/les → lui/leur → y → en. Je le lui donne. Je t'en ai parlé. Il y en a.",
  [("I'm giving it to him.", "Je le lui donne."),
   ("I told you about it.", "Je t'en ai parlé."),
   ("She lent it to me.", "Elle me l'a prêté."),
   ("I'm going to explain it to them.", "Je vais le leur expliquer.")])

C(S, "A2", "Possessive pronouns (le mien, la tienne…)", "[possessive pronoun]",
  "They agree with the thing owned: le mien / la mienne / les miens / les miennes; le tien…; le sien…; le nôtre / la nôtre / les nôtres; le leur / la leur / les leurs.",
  [("Is this your phone? — Yes, it's mine.", "C'est ton téléphone ? — Oui, c'est le mien."),
   ("My car is old, yours is new.", "Ma voiture est vieille, la tienne est neuve."),
   ("These aren't my keys. Mine are in my bag.", "Ce ne sont pas mes clés. Les miennes sont dans mon sac."),
   ("Our house is smaller than theirs.", "Notre maison est plus petite que la leur.")])

C(S, "A2", "celui / celle / ceux / celles (the one)", "[the one / the ones]",
  "celui (m), celle (f), ceux (m pl), celles (f pl) = the one(s). Always followed by -ci/-là, de, or qui/que: celui-ci, celle de ma sœur, ceux qui…",
  [("Which bag? This one or that one?", "Quel sac ? Celui-ci ou celui-là ?"),
   ("It's not my car, it's my sister's.", "Ce n'est pas ma voiture, c'est celle de ma sœur."),
   ("Those who want to can leave.", "Ceux qui veulent peuvent partir."),
   ("Of the two dresses, I prefer the one I bought yesterday.", "Des deux robes, je préfère celle que j'ai achetée hier.")])

C(S, "A2", "Relative qui vs que", "[relative: qui or que]",
  "qui = subject of the next verb (the man who lives…). que = object (the film that I saw). Test: is there already a subject after it? Then que.",
  [("The man who lives next door is a doctor.", "L'homme qui habite à côté est médecin."),
   ("The film I saw yesterday was great.", "Le film que j'ai vu hier était génial."),
   ("It's a book that everyone loves.", "C'est un livre que tout le monde adore."),
   ("I have a friend who speaks five languages.", "J'ai une amie qui parle cinq langues.")])

C(S, "A2", "Relative où (where, and when after a time word)", "[relative: where / when]",
  "où = where, and also 'when' after a time word: le jour où, l'année où, au moment où (never quand here).",
  [("That's the restaurant where we met.", "C'est le restaurant où on s'est rencontrés."),
   ("I remember the day I arrived.", "Je me souviens du jour où je suis arrivé."),
   ("The town where I grew up is tiny.", "La ville où j'ai grandi est toute petite."),
   ("The moment he called, I was in the shower.", "Au moment où il a appelé, j'étais sous la douche.")])

C(S, "B1", "Relative dont", "[relative: of / about which, whose]",
  "dont replaces de + noun after verbs and expressions with de: parler de, avoir besoin de, avoir peur de, être fier de. It also means 'whose': un ami dont le père…",
  [("That's the book I told you about.", "C'est le livre dont je t'ai parlé."),
   ("Here's everything you need.", "Voilà tout ce dont tu as besoin."),
   ("I have a friend whose father is a pilot.", "J'ai un ami dont le père est pilote."),
   ("It's something I'm proud of.", "C'est quelque chose dont je suis fier.")])

C(S, "A2", "ce qui / ce que (what = the thing that)", "[what, mid-sentence]",
  "'What' in the middle of a sentence = ce que (object) / ce qui (subject). Common for emphasis: Ce que je veux, c'est…",
  [("I don't know what he wants.", "Je ne sais pas ce qu'il veut."),
   ("What I want is to sleep.", "Ce que je veux, c'est dormir."),
   ("Tell me what happened.", "Dis-moi ce qui s'est passé."),
   ("What bothers me is the noise.", "Ce qui me dérange, c'est le bruit.")])

C(S, "A2", "tout / toute / tous / toutes, tout le monde", "[all / every / whole]",
  "tout le, toute la, tous les, toutes les = all / the whole / every. tout le monde = everyone (singular verb). tout = everything.",
  [("I worked all day.", "J'ai travaillé toute la journée."),
   ("Everyone is here.", "Tout le monde est là."),
   ("I run every morning.", "Je cours tous les matins."),
   ("I ate the whole cake.", "J'ai mangé tout le gâteau.")])

# ===== 3. Present tense & core verbs =====
S = "verbs"

C(S, "A1", "être, avoir, aller, faire (present)", "[core irregular verb]",
  "être: suis, es, est, sommes, êtes, sont. avoir: ai, as, a, avons, avez, ont. aller: vais, vas, va, allons, allez, vont. faire: fais, fais, fait, faisons, faites, font.",
  [("They're at home.", "Ils sont à la maison."),
   ("(vous) What are you doing this weekend?", "Qu'est-ce que vous faites ce week-end ?"),
   ("They're going to the beach.", "Elles vont à la plage."),
   ("We have two cats.", "Nous avons deux chats.")])

C(S, "A1", "pouvoir, vouloir, devoir + infinitive", "[can / want / must + verb]",
  "peux, peux, peut, pouvons, pouvez, peuvent. veux, veux, veut, voulons, voulez, veulent. dois, dois, doit, devons, devez, doivent. Followed directly by the infinitive.",
  [("Can you help me?", "Tu peux m'aider ?"),
   ("They want to leave early.", "Ils veulent partir tôt."),
   ("She has to work tomorrow.", "Elle doit travailler demain."),
   ("We can't come.", "On ne peut pas venir.")])

C(S, "A1", "prendre and venir families (present)", "[irregular: -prendre / -venir]",
  "prendre: prends, prends, prend, prenons, prenez, prennent (also apprendre, comprendre). venir: viens, viens, vient, venons, venez, viennent (also revenir, devenir, tenir).",
  [("I take the bus every day.", "Je prends le bus tous les jours."),
   ("They don't understand.", "Ils ne comprennent pas."),
   ("Are you coming tonight?", "Tu viens ce soir ?"),
   ("They're coming back tomorrow.", "Ils reviennent demain.")])

C(S, "A1", "finir, partir/sortir/dormir, attendre (present)", "[-ir / -re verb]",
  "finir: finis, finis, finit, finissons, finissez, finissent. partir: pars, pars, part, partons, partez, partent (sortir and dormir work the same: sors, dors). attendre: attends, attends, attend, attendons, attendez, attendent.",
  [("I finish work at six.", "Je finis le travail à six heures."),
   ("The train leaves in five minutes.", "Le train part dans cinq minutes."),
   ("The kids are sleeping.", "Les enfants dorment."),
   ("I'm waiting for you outside.", "Je t'attends dehors.")])

C(S, "A2", "-er verbs with spelling changes", "[-er verb spelling change]",
  "acheter → j'achète; préférer → je préfère; appeler → j'appelle; manger → nous mangeons; commencer → nous commençons.",
  [("I'm buying bread.", "J'achète du pain."),
   ("I'll call you tonight.", "Je t'appelle ce soir."),
   ("We eat at eight.", "Nous mangeons à huit heures."),
   ("She prefers tea.", "Elle préfère le thé.")])

C(S, "A2", "savoir vs connaître", "[to know: which verb?]",
  "savoir = know a fact or how to do something (+ que, si, où, or an infinitive). connaître = be familiar with a person, place or thing (+ noun).",
  [("Do you know where he lives?", "Tu sais où il habite ?"),
   ("I know Paris well.", "Je connais bien Paris."),
   ("She knows how to swim.", "Elle sait nager."),
   ("Do you know my brother?", "Tu connais mon frère ?")])

C(S, "A1", "Reflexive verbs (present)", "[reflexive verb]",
  "The pronoun matches the subject: je me, tu te, il se, nous nous, vous vous, ils se. Many daily-routine verbs: se lever, se coucher, se dépêcher, s'habiller, s'appeler.",
  [("I get up at seven.", "Je me lève à sept heures."),
   ("Hurry up!", "Dépêche-toi !"),
   ("We go to bed late.", "On se couche tard."),
   ("(vous) What's your name?", "Comment vous appelez-vous ?")])

C(S, "A1", "avoir where English uses 'to be'", "[avoir expression]",
  "avoir faim / soif / chaud / froid / peur / sommeil / raison / tort / de la chance, avoir X ans. English uses 'to be' for all of these.",
  [("I'm cold.", "J'ai froid."),
   ("You're right.", "Tu as raison."),
   ("My son is ten.", "Mon fils a dix ans."),
   ("She's afraid of the dark.", "Elle a peur du noir.")])

C(S, "A1", "faire expressions (weather, activities)", "[faire expression]",
  "Weather: il fait beau / chaud / froid. Activities: faire du sport, faire la cuisine, faire les courses, faire la vaisselle. Also faire attention = be careful.",
  [("The weather's nice today.", "Il fait beau aujourd'hui."),
   ("Be careful!", "Fais attention !"),
   ("I do the grocery shopping on Saturdays.", "Je fais les courses le samedi."),
   ("He does a lot of sport.", "Il fait beaucoup de sport.")])

C(S, "A1", "Near future: aller + infinitive", "[near future]",
  "aller + infinitive = going to. The negation wraps aller: je ne vais pas venir. Object pronouns go before the infinitive: je vais l'appeler.",
  [("I'm going to call her.", "Je vais l'appeler."),
   ("It's going to rain.", "Il va pleuvoir."),
   ("We're not going to have time.", "On ne va pas avoir le temps."),
   ("What are you going to do?", "Qu'est-ce que tu vas faire ?")])

C(S, "A1", "Recent past: venir de + infinitive", "[just did]",
  "venir (present) + de + infinitive = to have just done something. Not the passé composé.",
  [("I just ate.", "Je viens de manger."),
   ("She just left.", "Elle vient de partir."),
   ("We just arrived.", "On vient d'arriver."),
   ("The movie just started.", "Le film vient de commencer.")])

C(S, "A1", "être en train de + infinitive", "[in the middle of]",
  "être en train de + infinitive stresses an action in progress, especially when interrupted. Often the plain present is enough, but this is very common in speech.",
  [("I'm in the middle of eating, can I call you back?", "Je suis en train de manger, je peux te rappeler ?"),
   ("He's working, don't bother him.", "Il est en train de travailler, ne le dérange pas."),
   ("We were watching a movie.", "On était en train de regarder un film."),
   ("What are you doing right now?", "Qu'est-ce que tu es en train de faire ?")])

C(S, "A2", "Verb + à / de / nothing + infinitive", "[verb + infinitive link]",
  "No preposition: aimer, vouloir, pouvoir, devoir, aller, préférer. à: commencer à, apprendre à, réussir à, aider à. de: essayer de, oublier de, décider de, arrêter de, finir de.",
  [("I'm learning to drive.", "J'apprends à conduire."),
   ("I forgot to call you.", "J'ai oublié de t'appeler."),
   ("She stopped smoking.", "Elle a arrêté de fumer."),
   ("I like to cook.", "J'aime cuisiner.")])

C(S, "A2", "No preposition where English has one", "[verb: preposition or not?]",
  "These take a direct object in French: attendre (wait for), chercher (look for), écouter (listen to), regarder (look at), payer (pay for), demander (ask for).",
  [("I'm waiting for the bus.", "J'attends le bus."),
   ("I'm looking for my keys.", "Je cherche mes clés."),
   ("Listen to me!", "Écoute-moi !"),
   ("He paid for dinner.", "Il a payé le dîner.")])

C(S, "A2", "à where English has no preposition", "[verb + person]",
  "These take à where English has nothing: téléphoner à, répondre à, ressembler à, obéir à, demander à quelqu'un de faire. As pronouns: lui / leur.",
  [("I'm calling my sister.", "Je téléphone à ma sœur."),
   ("Answer the question!", "Réponds à la question !"),
   ("He looks like his father.", "Il ressemble à son père."),
   ("I asked my boss to leave early.", "J'ai demandé à mon chef de partir plus tôt.")])

C(S, "A2", "Reversed verbs: manquer à, plaire à", "[reversed verb: miss / like]",
  "manquer à and plaire à flip subject and object: Tu me manques = I miss you (lit. 'you are missing to me'). Ça me plaît = I like it.",
  [("I miss you.", "Tu me manques."),
   ("She misses her parents.", "Ses parents lui manquent."),
   ("Do you like the apartment?", "L'appartement te plaît ?"),
   ("We miss Paris.", "Paris nous manque.")])

C(S, "B1", "faire + infinitive (have something done, make someone)", "[have done / make someone]",
  "faire + infinitive = have something done, or make someone do something: Je fais réparer ma voiture. Ça me fait rire. Reflexive: se faire couper les cheveux.",
  [("I'm having my car repaired.", "Je fais réparer ma voiture."),
   ("That makes me laugh.", "Ça me fait rire."),
   ("She got her hair cut.", "Elle s'est fait couper les cheveux."),
   ("You made me wait an hour!", "Tu m'as fait attendre une heure !")])

# ===== 4. Past tenses =====
S = "past"

C(S, "A1", "Passé composé with avoir + irregular participles", "[passé composé]",
  "avoir + past participle. Irregulars: faire → fait, prendre → pris, voir → vu, mettre → mis, dire → dit, avoir → eu, être → été, boire → bu, lire → lu, pouvoir → pu, écrire → écrit.",
  [("I saw a great film.", "J'ai vu un super film."),
   ("What did you do yesterday?", "Qu'est-ce que tu as fait hier ?"),
   ("She took the train.", "Elle a pris le train."),
   ("We had a problem.", "On a eu un problème.")])

C(S, "A2", "Passé composé with être + agreement", "[passé composé: être verb]",
  "Movement / change-of-state verbs use être, and the participle agrees with the subject: aller, venir, arriver, partir, entrer, sortir, monter, descendre, naître, mourir, rester, tomber, devenir.",
  [("She left at noon.", "Elle est partie à midi."),
   ("We arrived late.", "Nous sommes arrivés en retard."),
   ("He fell down the stairs.", "Il est tombé dans l'escalier."),
   ("They (women) stayed home.", "Elles sont restées à la maison.")])

C(S, "A2", "Passé composé of reflexive verbs", "[passé composé: reflexive]",
  "Reflexive verbs always use être: je me suis levé(e). The participle usually agrees with the subject: elle s'est trompée, on s'est perdus.",
  [("I got up early.", "Je me suis levé tôt."),
   ("We got lost.", "On s'est perdus."),
   ("She made a mistake.", "Elle s'est trompée."),
   ("(vous) Did you have fun?", "Vous vous êtes bien amusés ?")])

C(S, "A2", "Imparfait for description and states", "[past: description]",
  "Imparfait for background, description and states in the past: weather, feelings, age, what was going on. Stem = nous form minus -ons, + -ais, -ais, -ait, -ions, -iez, -aient. être → j'étais.",
  [("The weather was nice and the sun was shining.", "Il faisait beau et le soleil brillait."),
   ("I was tired.", "J'étais fatigué."),
   ("The house was big and there was a garden.", "La maison était grande et il y avait un jardin."),
   ("She was wearing a red dress.", "Elle portait une robe rouge.")])

C(S, "A2", "Imparfait for past habits (used to)", "[past: used to]",
  "Imparfait for repeated or habitual past actions: 'used to' / 'would'. Often with quand j'étais petit, tous les étés, souvent, d'habitude.",
  [("When I was little, I used to play soccer.", "Quand j'étais petit, je jouais au foot."),
   ("We went to the beach every summer.", "On allait à la plage tous les étés."),
   ("My grandfather would tell us stories.", "Mon grand-père nous racontait des histoires."),
   ("I always took the bus.", "Je prenais toujours le bus.")])

C(S, "A2", "Imparfait vs passé composé: background + event", "[two past tenses]",
  "The ongoing background action is in the imparfait; the event that happens or interrupts is in the passé composé: Je dormais quand il a appelé.",
  [("I was sleeping when he called.", "Je dormais quand il a appelé."),
   ("We were eating when someone knocked on the door.", "On mangeait quand quelqu'un a frappé à la porte."),
   ("It was raining, so I stayed home.", "Il pleuvait, alors je suis resté à la maison."),
   ("I met him when I was living in Lyon.", "Je l'ai rencontré quand j'habitais à Lyon.")])

C(S, "B1", "Verbs whose meaning changes with the past tense", "[tense changes the meaning]",
  "je devais = I was supposed to / j'ai dû = I had to (and did). je savais = I knew / j'ai su = I found out. je pouvais = I was able / j'ai pu = I managed to.",
  [("I was supposed to see her, but she cancelled.", "Je devais la voir, mais elle a annulé."),
   ("I had to leave early.", "J'ai dû partir tôt."),
   ("I found out the truth yesterday.", "J'ai su la vérité hier."),
   ("I managed to finish on time.", "J'ai pu finir à temps.")])

C(S, "B1", "Plus-que-parfait (past before the past)", "[past before the past]",
  "Imparfait of avoir/être + past participle, for an action that came before another past action: Quand je suis arrivé, il était déjà parti.",
  [("When I arrived, he had already left.", "Quand je suis arrivé, il était déjà parti."),
   ("I had never seen the sea before.", "Je n'avais jamais vu la mer avant."),
   ("She told me she had lost her keys.", "Elle m'a dit qu'elle avait perdu ses clés."),
   ("We had already eaten.", "On avait déjà mangé.")])

# ===== 5. Future, conditional, si =====
S = "future"

C(S, "A2", "Futur simple + irregular stems", "[simple future]",
  "Infinitive + -ai, -as, -a, -ons, -ez, -ont. Irregular stems: être → ser-, avoir → aur-, aller → ir-, faire → fer-, pouvoir → pourr-, venir → viendr-, voir → verr-, savoir → saur-, vouloir → voudr-.",
  [("I'll be there at eight.", "Je serai là à huit heures."),
   ("We'll see.", "On verra."),
   ("You'll have time tomorrow.", "Tu auras le temps demain."),
   ("They'll go to Spain next year.", "Ils iront en Espagne l'année prochaine.")])

C(S, "B1", "quand + future (English uses the present)", "[when + future event]",
  "After quand, lorsque, dès que, for a future action French uses the future where English uses the present: Quand j'arriverai, je t'appellerai.",
  [("When I arrive, I'll call you.", "Quand j'arriverai, je t'appellerai."),
   ("When you're older, you'll understand.", "Quand tu seras plus grand, tu comprendras."),
   ("As soon as I know, I'll tell you.", "Dès que je saurai, je te le dirai."),
   ("Call me when you're there.", "Appelle-moi quand tu seras là.")])

C(S, "A2", "Conditional for politeness and advice", "[polite request / advice]",
  "Conditional = future stem + imparfait endings: je voudrais, j'aimerais, tu devrais, vous pourriez, ça serait. It softens requests and gives advice.",
  [("I'd like a coffee, please.", "Je voudrais un café, s'il vous plaît."),
   ("You should rest.", "Tu devrais te reposer."),
   ("(vous) Could you help me?", "Vous pourriez m'aider ?"),
   ("It would be nice to see you.", "Ça serait sympa de te voir.")])

C(S, "A2", "si + present → present / future / imperative", "[if: real condition]",
  "si + present, then present, future or imperative in the main clause: S'il pleut, on restera à la maison. Never the future right after si.",
  [("If it rains, we'll stay home.", "S'il pleut, on restera à la maison."),
   ("If you're tired, go to bed.", "Si tu es fatigué, va te coucher."),
   ("If you want, I can help you.", "Si tu veux, je peux t'aider."),
   ("If I have time, I'll stop by.", "Si j'ai le temps, je passerai.")])

C(S, "B1", "si + imparfait → conditional", "[if: hypothetical]",
  "si + imparfait, then conditional in the main clause: Si j'avais le temps, je viendrais. Never the conditional right after si.",
  [("If I had more money, I'd travel.", "Si j'avais plus d'argent, je voyagerais."),
   ("If I were you, I'd tell him.", "Si j'étais toi, je lui dirais."),
   ("If she lived closer, we'd see each other more often.", "Si elle habitait plus près, on se verrait plus souvent."),
   ("What would you do if you won the lottery?", "Qu'est-ce que tu ferais si tu gagnais au loto ?")])

C(S, "B1", "Et si on + imparfait (suggestions)", "[suggestion: how about…]",
  "Et si + imparfait makes a casual suggestion: Et si on allait au cinéma ? = How about going to the movies?",
  [("How about going to the movies?", "Et si on allait au cinéma ?"),
   ("What if we ordered a pizza?", "Et si on commandait une pizza ?"),
   ("How about taking a break?", "Et si on faisait une pause ?"),
   ("What if you called her?", "Et si tu l'appelais ?")])

C(S, "B1", "Past conditional for regret (j'aurais dû)", "[should have / could have]",
  "Conditional of avoir/être + past participle: j'aurais dû (I should have), j'aurais pu (I could have), j'aurais aimé (I would have liked), je serais venu (I would have come).",
  [("I should have called you.", "J'aurais dû t'appeler."),
   ("You could have told me!", "Tu aurais pu me le dire !"),
   ("I would have liked to come.", "J'aurais aimé venir."),
   ("We should have left earlier.", "On aurait dû partir plus tôt.")])

# ===== 6. Subjunctive =====
S = "subjunctive"

C(S, "B1", "il faut que + subjunctive", "[it's necessary that]",
  "il faut que + subjonctif. Common irregulars: être → sois, avoir → aie, faire → fasse, aller → aille, pouvoir → puisse, savoir → sache, venir → vienne, partir → parte.",
  [("I have to go.", "Il faut que je parte."),
   ("You have to be patient.", "Il faut que tu sois patient."),
   ("We have to do the shopping.", "Il faut qu'on fasse les courses."),
   ("She has to come with us.", "Il faut qu'elle vienne avec nous.")])

C(S, "B1", "vouloir que + subjunctive (want someone to)", "[want someone to]",
  "When the subjects differ, French uses vouloir que + subjunctive where English uses an infinitive: I want you to come = Je veux que tu viennes. Same subject → infinitive: je veux venir.",
  [("I want you to come.", "Je veux que tu viennes."),
   ("My parents want me to study medicine.", "Mes parents veulent que je fasse médecine."),
   ("Do you want me to help you?", "Tu veux que je t'aide ?"),
   ("She'd like us to be on time.", "Elle aimerait qu'on soit à l'heure.")])

C(S, "B1", "Emotion + que + subjunctive", "[feeling + that]",
  "After expressions of emotion (content que, triste que, avoir peur que, regretter que, c'est dommage que), use the subjunctive.",
  [("I'm glad you're here.", "Je suis content que tu sois là."),
   ("It's a shame you can't come.", "C'est dommage que tu ne puisses pas venir."),
   ("I'm afraid it's too late.", "J'ai peur que ce soit trop tard."),
   ("She's sad that you're leaving.", "Elle est triste que tu partes.")])

C(S, "B1", "bien que / pour que / avant que / à moins que", "[conjunction + subjunctive]",
  "bien que (although), pour que (so that), avant que (before), à moins que (unless), sans que (without) + subjunctive. Note: après que takes the indicative.",
  [("Although it's raining, we're going out.", "Bien qu'il pleuve, on sort."),
   ("I'm explaining so that you understand.", "Je t'explique pour que tu comprennes."),
   ("Let's go home before it gets dark.", "Rentrons avant qu'il fasse nuit."),
   ("We'll go to the beach, unless it rains.", "On ira à la plage, à moins qu'il pleuve.")])

C(S, "B1", "je pense que (indicative) vs je ne pense pas que (subjunctive)", "[opinion: which mood?]",
  "Affirmative opinions (je pense que, je crois que, je trouve que) take the indicative. Negative or doubtful ones (je ne pense pas que, je doute que) take the subjunctive.",
  [("I think he's right.", "Je pense qu'il a raison."),
   ("I don't think he's right.", "Je ne pense pas qu'il ait raison."),
   ("I don't think it's possible.", "Je ne crois pas que ce soit possible."),
   ("I think she'll come.", "Je pense qu'elle viendra.")])

# ===== 7. Time =====
S = "time"

C(S, "A2", "depuis + present (still ongoing)", "[for / since: still ongoing]",
  "For something that started in the past and is still going on, French uses the present + depuis: I've lived here for two years = J'habite ici depuis deux ans.",
  [("I've lived here for two years.", "J'habite ici depuis deux ans."),
   ("I've been waiting for an hour!", "J'attends depuis une heure !"),
   ("She's been sick since Monday.", "Elle est malade depuis lundi."),
   ("How long have you been learning French?", "Tu apprends le français depuis combien de temps ?")])

C(S, "A2", "pendant vs pour (for + duration)", "[for: finished or planned?]",
  "pendant = for a duration that is finished or general: j'ai dormi pendant dix heures. pour = intended duration, with partir / venir / aller: je pars pour une semaine.",
  [("I slept for ten hours.", "J'ai dormi pendant dix heures."),
   ("I'm leaving for a week.", "Je pars pour une semaine."),
   ("We lived in Spain for three years.", "On a habité en Espagne pendant trois ans."),
   ("He's coming for the weekend.", "Il vient pour le week-end.")])

C(S, "A2", "il y a (ago) / ça fait… que (it's been)", "[ago / it's been]",
  "il y a + time = ago, with a past tense: je l'ai vu il y a deux jours. ça fait + time + que = it's been…: ça fait trois ans que je travaille ici.",
  [("I saw him two days ago.", "Je l'ai vu il y a deux jours."),
   ("I've been working here for three years now.", "Ça fait trois ans que je travaille ici."),
   ("We met ten years ago.", "On s'est rencontrés il y a dix ans."),
   ("I haven't seen her in a long time.", "Ça fait longtemps que je ne l'ai pas vue.")])

C(S, "A2", "dans vs en + time", "[in X time]",
  "dans + time = in, counting from now: je pars dans dix minutes. en + time = within, how long it takes: je l'ai fait en dix minutes.",
  [("I'm leaving in ten minutes.", "Je pars dans dix minutes."),
   ("I did it in ten minutes.", "Je l'ai fait en dix minutes."),
   ("The train arrives in an hour.", "Le train arrive dans une heure."),
   ("You can get there in two hours by car.", "On y va en deux heures en voiture.")])

C(S, "A1", "Clock time, dates, months, seasons", "[time / date / season]",
  "Il est 9 heures (it's 9). à 9 heures (at 9). le 3 mai (no 'on'). en mai, en 2025. en été / en automne / en hiver, but au printemps.",
  [("It's nine o'clock.", "Il est neuf heures."),
   ("My birthday is on May 3rd.", "Mon anniversaire, c'est le 3 mai."),
   ("We're going to Italy in the summer.", "On va en Italie en été."),
   ("The flowers come out in spring.", "Les fleurs sortent au printemps.")])

C(S, "A2", "déjà, toujours, encore, ne… plus, ne… pas encore", "[already / still / anymore / not yet]",
  "déjà = already / ever. toujours = still / always. encore = still / again. ne… plus = not anymore. ne… pas encore = not yet.",
  [("Have you already eaten?", "Tu as déjà mangé ?"),
   ("He still lives with his parents.", "Il habite toujours chez ses parents."),
   ("I don't smoke anymore.", "Je ne fume plus."),
   ("She hasn't arrived yet.", "Elle n'est pas encore arrivée.")])

# ===== 8. Place =====
S = "place"

C(S, "A1", "Cities and countries: à / en / au / aux", "[preposition: city / country]",
  "City: à (à Paris). Feminine countries (most ending in -e): en (en France). Masculine: au (au Japon, au Canada). Plural: aux (aux États-Unis). Coming from: de / du / des.",
  [("I live in Lyon, in France.", "J'habite à Lyon, en France."),
   ("She works in Japan.", "Elle travaille au Japon."),
   ("We're going to the United States.", "On va aux États-Unis."),
   ("He comes from Canada.", "Il vient du Canada.")])

C(S, "A2", "à vs chez vs dans", "[at / to: which preposition?]",
  "chez + a person or a business named after one (chez moi, chez le médecin, chez le coiffeur). à + a place (à la pharmacie, à l'école). dans = inside an enclosed space (dans la cuisine).",
  [("I'm going to the doctor's.", "Je vais chez le médecin."),
   ("She's at the pharmacy.", "Elle est à la pharmacie."),
   ("The cat is in the kitchen.", "Le chat est dans la cuisine."),
   ("Come over to my place tonight.", "Viens chez moi ce soir.")])

C(S, "A1", "Transport: en voiture vs à pied", "[by + transport]",
  "en for vehicles you get inside: en voiture, en train, en bus, en avion. à for what you ride on, or your feet: à pied, à vélo, à moto, à cheval.",
  [("I go to work by bike.", "Je vais au travail à vélo."),
   ("We're going by car.", "On y va en voiture."),
   ("She walks to school.", "Elle va à l'école à pied."),
   ("They're traveling by train.", "Ils voyagent en train.")])

C(S, "A1", "Location words: with or without de", "[location word]",
  "With de: en face de, à côté de, près de, loin de, au bout de. Without de: devant, derrière, sur, sous, entre, dans.",
  [("The bakery is across from the church.", "La boulangerie est en face de l'église."),
   ("There's a park behind the school.", "Il y a un parc derrière l'école."),
   ("The station is near the hotel.", "La gare est près de l'hôtel."),
   ("My bag is under the table.", "Mon sac est sous la table.")])

C(S, "A2", "Noun + noun: de / à / en", "[noun + noun link]",
  "de = contents or kind (un jus d'orange, une tasse de café = a cup of coffee). à = purpose or flavor (une tasse à café = a coffee cup, une glace à la fraise). en = material (une table en bois).",
  [("I'd like an orange juice.", "Je voudrais un jus d'orange."),
   ("Where are the coffee cups?", "Où sont les tasses à café ?"),
   ("We bought a wooden table.", "On a acheté une table en bois."),
   ("She loves strawberry ice cream.", "Elle adore la glace à la fraise.")])

C(S, "A2", "Adjective + preposition (fier de, en colère contre…)", "[adjective + preposition]",
  "fier de, content de, sûr de, capable de; en colère contre, fâché contre; gentil avec, sympa avec; prêt à; nul en, fort en (a subject).",
  [("I'm proud of you.", "Je suis fier de toi."),
   ("She's angry at me.", "Elle est en colère contre moi."),
   ("He's always nice to me.", "Il est toujours gentil avec moi."),
   ("I'm bad at math.", "Je suis nul en maths.")])

# ===== 9. Sentence mechanics =====
S = "sentence"

C(S, "A1", "c'est vs il/elle est", "[c'est or il/elle est]",
  "c'est + determiner + noun (c'est mon frère) and c'est + adjective for a general situation (c'est génial). il/elle est + adjective about a specific person or thing (il est grand), or a bare profession.",
  [("He's my brother.", "C'est mon frère."),
   ("He's tall.", "Il est grand."),
   ("That's great!", "C'est génial !"),
   ("The soup? It's cold.", "La soupe ? Elle est froide.")])

C(S, "A1", "il y a (there is) vs c'est (it is)", "[there is / it is]",
  "il y a = there is / there are (something exists). c'est = it / that is (identifying or describing). Il y a un problème vs C'est un problème.",
  [("There's a problem.", "Il y a un problème."),
   ("There are a lot of tourists in the summer.", "Il y a beaucoup de touristes en été."),
   ("It's a big problem.", "C'est un gros problème."),
   ("Is there a pharmacy near here?", "Il y a une pharmacie près d'ici ?")])

C(S, "A1", "Questions in three registers", "[question: register in brackets]",
  "Casual: intonation, question word at the end (Tu vas où ?). Neutral: est-ce que (Où est-ce que tu vas ?). Formal: inversion (Où vas-tu ?). Never mix est-ce que with inversion.",
  [("(casual) Where are you going?", "Tu vas où ?"),
   ("(est-ce que) Why are you laughing?", "Pourquoi est-ce que tu ris ?"),
   ("(inversion) Where do you live?", "Où habitez-vous ?"),
   ("(est-ce que) What time does the movie start?", "À quelle heure est-ce que le film commence ?")])

C(S, "A2", "'What': quel / qu'est-ce que / quoi", "[which 'what'?]",
  "quel(le) + noun, or before être (Quelle heure est-il ? Quel est ton numéro ?). qu'est-ce que = what, at the start of a question. quoi = what, at the end or after a preposition (Tu fais quoi ? De quoi tu parles ?).",
  [("What time is it?", "Quelle heure est-il ?"),
   ("What are you doing?", "Qu'est-ce que tu fais ?"),
   ("What are you talking about?", "De quoi tu parles ?"),
   ("What's your phone number?", "Quel est ton numéro de téléphone ?")])

C(S, "A2", "ne… jamais / rien / personne", "[negation: never / nothing / no one]",
  "ne… jamais (never), ne… rien (nothing), ne… personne (no one). In the passé composé, rien and jamais go before the participle, personne after it: je n'ai rien vu, je n'ai vu personne.",
  [("I never eat meat.", "Je ne mange jamais de viande."),
   ("I didn't see anything.", "Je n'ai rien vu."),
   ("I don't know anyone here.", "Je ne connais personne ici."),
   ("I didn't see anyone.", "Je n'ai vu personne.")])

C(S, "B1", "Negative subjects (Personne ne…, Rien ne…) and aucun", "[nobody / nothing / none]",
  "As subjects: Personne n'est venu. Rien ne marche. aucun(e) = not a single: Je n'ai aucune idée. Aucun de mes amis n'était là.",
  [("Nobody came.", "Personne n'est venu."),
   ("Nothing works in this apartment.", "Rien ne marche dans cet appartement."),
   ("I have no idea.", "Je n'ai aucune idée."),
   ("None of my friends were there.", "Aucun de mes amis n'était là.")])

C(S, "B1", "ne… que (only)", "[only]",
  "ne… que = only, with que placed right before the thing restricted: Je n'ai que dix euros. seulement also works: J'ai seulement dix euros.",
  [("I only have ten euros.", "Je n'ai que dix euros."),
   ("She only drinks water.", "Elle ne boit que de l'eau."),
   ("There are only two of us.", "On n'est que deux."),
   ("He only thinks about work.", "Il ne pense qu'au travail.")])

C(S, "A2", "Comparisons: plus / moins / aussi… que, autant de", "[comparison]",
  "plus / moins / aussi + adjective or adverb + que. With nouns: plus de / moins de / autant de + noun + que.",
  [("My brother is taller than me.", "Mon frère est plus grand que moi."),
   ("It's cheaper than in Paris.", "C'est moins cher qu'à Paris."),
   ("She's as tall as her mother.", "Elle est aussi grande que sa mère."),
   ("I have as much work as you.", "J'ai autant de travail que toi.")])

C(S, "A2", "meilleur vs mieux", "[better: adjective or adverb?]",
  "meilleur = better, adjective, describes a noun and agrees (meilleure, meilleurs). mieux = better, adverb, describes a verb (tu chantes mieux). I feel better = je me sens mieux. le meilleur / le mieux = the best.",
  [("This restaurant is better.", "Ce restaurant est meilleur."),
   ("She sings better than me.", "Elle chante mieux que moi."),
   ("I feel better today.", "Je me sens mieux aujourd'hui."),
   ("It's the best pizza in town.", "C'est la meilleure pizza de la ville.")])

C(S, "A2", "Superlatives (la ville la plus chère)", "[superlative]",
  "le / la / les plus (or moins) + adjective. If the adjective follows the noun, repeat the article: la ville la plus chère. 'in' after a superlative = de: le plus grand du monde.",
  [("It's the most expensive city in France.", "C'est la ville la plus chère de France."),
   ("He's the tallest in the class.", "C'est le plus grand de la classe."),
   ("It's the least interesting movie.", "C'est le film le moins intéressant."),
   ("These are the most beautiful beaches in the world.", "Ce sont les plus belles plages du monde.")])

C(S, "A2", "si / tellement… que, trop… pour", "[so… that / too… to]",
  "si / tellement + adjective (+ que) = so… (that). tellement de + noun = so much / so many. trop + adjective + pour + infinitive = too… to.",
  [("It was so hot that we stayed inside.", "Il faisait tellement chaud qu'on est restés à l'intérieur."),
   ("He's too young to drive.", "Il est trop jeune pour conduire."),
   ("I'm so tired!", "Je suis tellement fatigué !"),
   ("There were so many people!", "Il y avait tellement de monde !")])

C(S, "A2", "Adverb placement", "[adverb position]",
  "Adverbs go after the conjugated verb: il parle vite. In compound tenses, short adverbs (bien, mal, déjà, beaucoup, trop, vraiment, encore) go between the auxiliary and the participle: j'ai bien dormi.",
  [("I slept well.", "J'ai bien dormi."),
   ("He talks too fast.", "Il parle trop vite."),
   ("We ate a lot.", "On a beaucoup mangé."),
   ("I really liked the movie.", "J'ai vraiment aimé le film.")])

C(S, "B1", "Emphasis: c'est… qui / c'est… que", "[emphasis: it's X who / that]",
  "c'est + element + qui (when it's the subject) / que (anything else): C'est moi qui paie. C'est demain qu'on part. After qui, the verb agrees with the pronoun: c'est toi qui as tort.",
  [("I'm the one paying.", "C'est moi qui paie."),
   ("It's tomorrow that we're leaving.", "C'est demain qu'on part."),
   ("That's what I want.", "C'est ça que je veux."),
   ("You're the one who's wrong.", "C'est toi qui as tort.")])

C(S, "A2", "Connectors: comme, alors, pourtant, quand même", "[linking word]",
  "Cause: parce que (neutral), car (written), comme (at the start: since). Result: donc, alors, du coup (spoken). Contrast: mais, pourtant (yet), quand même (anyway).",
  [("Since it was raining, we stayed home.", "Comme il pleuvait, on est restés à la maison."),
   ("I'm tired, so I'm going to bed.", "Je suis fatigué, alors je vais me coucher."),
   ("He's rich, yet he's not happy.", "Il est riche, pourtant il n'est pas heureux."),
   ("It was expensive, but I bought it anyway.", "C'était cher, mais je l'ai acheté quand même.")])

C(S, "B1", "Gérondif: en + -ant", "[while / by doing]",
  "en + present participle (nous form minus -ons, + -ant) = while / by doing: en marchant, en rentrant. Irregular: en étant, en ayant, en sachant.",
  [("I listen to music while I cook.", "J'écoute de la musique en cuisinant."),
   ("I saw her on my way home.", "Je l'ai vue en rentrant."),
   ("You learn by practicing.", "On apprend en pratiquant."),
   ("He broke his arm skiing.", "Il s'est cassé le bras en faisant du ski.")])

C(S, "B1", "Reported speech (dire que, demander si)", "[reported speech]",
  "Statements: dire que. Yes/no questions: demander si. Other questions keep the question word; 'what' becomes ce que / ce qui. In the past: present → imparfait, future → conditional.",
  [("He says he's tired.", "Il dit qu'il est fatigué."),
   ("She asked me if I was coming.", "Elle m'a demandé si je venais."),
   ("He asked me what I wanted.", "Il m'a demandé ce que je voulais."),
   ("They told me they'd be late.", "Ils m'ont dit qu'ils seraient en retard.")])

C(S, "B1", "on (or se) instead of the passive", "[English passive]",
  "French often uses on where English uses the passive: On m'a volé mon vélo (My bike was stolen). Also se + verb: Ce plat se mange froid.",
  [("My bike was stolen.", "On m'a volé mon vélo."),
   ("French is spoken here.", "Ici, on parle français."),
   ("I was told to wait.", "On m'a dit d'attendre."),
   ("This dish is eaten cold.", "Ce plat se mange froid.")])

C(S, "A2", "Exclamations: quel !, qu'est-ce que…, comme…", "[exclamation]",
  "quel(le)(s) + noun: Quel temps ! Quelle bonne idée ! With a clause: Qu'est-ce que c'est beau ! / Comme il est gentil !",
  [("What weather!", "Quel temps !"),
   ("It's so beautiful!", "Qu'est-ce que c'est beau !"),
   ("What a great idea!", "Quelle bonne idée !"),
   ("He's so nice!", "Comme il est gentil !")])

# ===== 10. Idioms =====
S = "idioms"

C(S, "A1", "ça marche", "[idiom: casual OK / it works]",
  "Casual 'OK / sounds good / works for me'. Literal use too: ça ne marche pas = it doesn't work.",
  [("Eight o'clock at the café? — Sounds good!", "Huit heures au café ? — Ça marche !"),
   ("I'll call you tomorrow. — OK!", "Je t'appelle demain. — Ça marche !"),
   ("My phone doesn't work.", "Mon téléphone ne marche pas."),
   ("Does Saturday work for you?", "Samedi, ça marche pour toi ?")])

C(S, "A1", "ce n'est pas grave", "[idiom: no big deal]",
  "'It's no big deal / don't worry about it.' Spoken: c'est pas grave.",
  [("Sorry I'm late. — No big deal.", "Désolé, je suis en retard. — Ce n'est pas grave."),
   ("I broke a glass. — Don't worry about it.", "J'ai cassé un verre. — Ce n'est pas grave."),
   ("If you can't come, it's no big deal.", "Si tu ne peux pas venir, ce n'est pas grave."),
   ("It's nothing serious, just a cold.", "Ce n'est pas grave, c'est juste un rhume.")])

C(S, "A2", "tant pis / tant mieux", "[idiom: oh well / so much the better]",
  "tant pis = too bad / oh well (accepting something bad). tant mieux = good / so much the better.",
  [("The museum is closed. — Oh well, we'll come back tomorrow.", "Le musée est fermé. — Tant pis, on reviendra demain."),
   ("It's stopped raining. — Good!", "Il ne pleut plus. — Tant mieux !"),
   ("He doesn't want to come? Too bad for him.", "Il ne veut pas venir ? Tant pis pour lui."),
   ("You found your keys? Great.", "Tu as retrouvé tes clés ? Tant mieux.")])

C(S, "A2", "ça m'est égal", "[idiom: I don't mind]",
  "'I don't mind / it's all the same to me.' Change the pronoun: ça lui est égal. Blunter: je m'en fiche.",
  [("Pizza or sushi? — I don't mind.", "Pizza ou sushis ? — Ça m'est égal."),
   ("What people think doesn't matter to me.", "Ce que les gens pensent, ça m'est égal."),
   ("Inside or outside? — I don't care.", "Dedans ou dehors ? — Ça m'est égal."),
   ("Does she mind? — No, it's all the same to her.", "Ça la dérange ? — Non, ça lui est égal.")])

C(S, "A2", "n'importe quoi / n'importe où", "[idiom: nonsense / anything / anywhere]",
  "C'est n'importe quoi ! = That's nonsense! Also 'anything at all'. Family: n'importe qui (anyone), n'importe où (anywhere), n'importe quand (anytime).",
  [("That's nonsense!", "C'est n'importe quoi !"),
   ("He talks nonsense.", "Il dit n'importe quoi."),
   ("I'm so hungry I'd eat anything.", "J'ai tellement faim que je mangerais n'importe quoi."),
   ("You can sit anywhere.", "Tu peux t'asseoir n'importe où.")])

C(S, "A2", "quand même", "[idiom: anyway / come on]",
  "'Anyway / still' (on est sortis quand même) or an emphatic 'come on / really' (c'est quand même cher !). Merci quand même = thanks anyway.",
  [("It was raining, but we went out anyway.", "Il pleuvait, mais on est sortis quand même."),
   ("Come on, you could have told me!", "Tu aurais quand même pu me le dire !"),
   ("It's still pretty expensive!", "C'est quand même cher !"),
   ("Thanks anyway.", "Merci quand même.")])

C(S, "A2", "avoir hâte (de)", "[idiom: can't wait]",
  "avoir hâte de + infinitive (or que + subjunctive) = can't wait / be looking forward to. On its own: J'ai hâte !",
  [("I can't wait to see you!", "J'ai hâte de te voir !"),
   ("We're leaving tomorrow! — I can't wait!", "On part demain ! — J'ai hâte !"),
   ("She can't wait to be on vacation.", "Elle a hâte d'être en vacances."),
   ("I can't wait for this to be over.", "J'ai hâte que ce soit fini.")])

C(S, "A2", "en avoir marre (de)", "[idiom: fed up]",
  "en avoir marre (de) = to be fed up (with), sick of. Keep the en: J'en ai marre de cette pluie. Softer: j'en ai assez.",
  [("I'm fed up with this rain.", "J'en ai marre de cette pluie."),
   ("I'm sick of waiting.", "J'en ai marre d'attendre."),
   ("He's fed up with his job.", "Il en a marre de son travail."),
   ("Enough! I've had it!", "Ça suffit ! J'en ai marre !")])

C(S, "A2", "sans blague", "[idiom: no way / seriously?]",
  "'No way! / Seriously? / You're kidding!' — reacting to surprising news. Also: c'est pas vrai !",
  [("I'm getting married. — No way!", "Je me marie. — Sans blague !"),
   ("She quit her job? Seriously?", "Elle a quitté son travail ? Sans blague ?"),
   ("I won the lottery. — You're kidding!", "J'ai gagné au loto. — Sans blague !"),
   ("No kidding, is it really true?", "Sans blague, c'est vrai ?")])

C(S, "A1", "on se connaît ? / se connaître", "[idiom: have we met?]",
  "'Have we met? / Do we know each other?' se connaître also means to meet / get to know each other: on s'est connus à la fac.",
  [("Sorry, have we met?", "Pardon, on se connaît ?"),
   ("We've known each other for ten years.", "On se connaît depuis dix ans."),
   ("We met in college.", "On s'est connus à la fac."),
   ("(vous) Do you two know each other?", "Vous vous connaissez ?")])

C(S, "A1", "tout à l'heure / à toute", "[idiom: a little while (today)]",
  "tout à l'heure = a little while ago OR in a little while, within today. À tout à l'heure = see you later (today). Casual: À toute ! For later in general: À plus !",
  [("See you later (today)!", "À tout à l'heure !"),
   ("I saw her a little while ago.", "Je l'ai vue tout à l'heure."),
   ("I'll call you in a bit.", "Je t'appelle tout à l'heure."),
   ("(casual) See ya later!", "À toute !")])

C(S, "A2", "ça te dit ?", "[idiom: feel like it?]",
  "'Do you feel like it? / Interested?' ça te dit de + infinitive ? Answers: Oui, ça me dit bien / Non, ça ne me dit rien.",
  [("We're going to the beach. Interested?", "On va à la plage. Ça te dit ?"),
   ("Do you feel like going to the movies?", "Ça te dit d'aller au cinéma ?"),
   ("Sushi tonight, how does that sound?", "Des sushis ce soir, ça te dit ?"),
   ("A walk? — Yeah, I'd like that.", "Une balade ? — Oui, ça me dit bien.")])

C(S, "A2", "ça te va ?", "[idiom: does that work for you?]",
  "'Does that work for you? / Is that OK?' Answer: ça me va. About clothes: ça te va bien = it suits you.",
  [("Tomorrow at ten, does that work for you?", "Demain à dix heures, ça te va ?"),
   ("That dress really suits you.", "Cette robe te va très bien."),
   ("Is that OK with you? — Yes, that works.", "Ça te va ? — Oui, ça me va."),
   ("Does that work for everyone?", "Ça va à tout le monde ?")])

C(S, "A2", "je t'en prie / je vous en prie", "[idiom: you're welcome / go ahead]",
  "'You're welcome' (warmer than de rien) and 'please, go ahead'. Formal: je vous en prie.",
  [("Thanks for your help. — You're welcome.", "Merci pour ton aide. — Je t'en prie."),
   ("(vous) Can I sit here? — Please, go ahead.", "Je peux m'asseoir ici ? — Je vous en prie."),
   ("(vous) Thank you, sir. — You're welcome, ma'am.", "Merci, monsieur. — Je vous en prie, madame."),
   ("Go ahead, after you.", "Je t'en prie, vas-y.")])

C(S, "A1", "ça fait longtemps", "[idiom: long time]",
  "Ça fait longtemps ! = Long time no see! ça fait longtemps que + present (still going on) or negative past: ça fait longtemps que je ne l'ai pas vu.",
  [("Hi! Long time no see!", "Salut ! Ça fait longtemps !"),
   ("Have you been waiting long?", "Ça fait longtemps que tu attends ?"),
   ("I haven't seen him in a long time.", "Ça fait longtemps que je ne l'ai pas vu."),
   ("It's been ages!", "Ça fait une éternité !")])

C(S, "A1", "quoi de neuf ?", "[idiom: what's new?]",
  "'What's new? / What's up?' Answers: Rien de spécial / Pas grand-chose.",
  [("Hey, what's new?", "Salut, quoi de neuf ?"),
   ("What's up? — Not much.", "Quoi de neuf ? — Pas grand-chose."),
   ("Nothing special, and you?", "Rien de spécial, et toi ?"),
   ("So, what's new with you?", "Alors, quoi de neuf de ton côté ?")])

C(S, "A2", "du coup", "[idiom: spoken 'so']",
  "Spoken 'so / as a result'. Very frequent in speech; in writing prefer donc or alors.",
  [("The train was cancelled, so I took the bus.", "Le train a été annulé, du coup j'ai pris le bus."),
   ("So, what are we doing?", "Du coup, on fait quoi ?"),
   ("She was sick, so she didn't come.", "Elle était malade, du coup elle n'est pas venue."),
   ("I forgot my wallet, so can you pay?", "J'ai oublié mon portefeuille, du coup tu peux payer ?")])

C(S, "A2", "en fait", "[idiom: actually]",
  "'Actually / in fact', used to correct or add the real information. Very common at the start of a sentence.",
  [("Actually, I'm not hungry.", "En fait, je n'ai pas faim."),
   ("I thought he was French, but actually he's Belgian.", "Je pensais qu'il était français, mais en fait il est belge."),
   ("Actually, it's simpler than that.", "En fait, c'est plus simple que ça."),
   ("Are you coming? — Actually, no.", "Tu viens ? — En fait, non.")])

C(S, "A2", "bref", "[idiom: anyway / long story short]",
  "'Anyway / long story short', to wrap up or cut a story short.",
  [("Anyway, it was a long day.", "Bref, c'était une longue journée."),
   ("Long story short, we missed the train.", "Bref, on a raté le train."),
   ("Anyway, let's not talk about it anymore.", "Bref, n'en parlons plus."),
   ("In short, everything went well.", "Bref, tout s'est bien passé.")])

C(S, "A2", "enfin", "[idiom: finally / well, I mean]",
  "Two uses: 'finally / at last' (Enfin !) and a self-correction 'well… I mean' (Il est sympa… enfin, la plupart du temps).",
  [("Finally! You're here!", "Enfin ! Tu es là !"),
   ("He's nice… well, most of the time.", "Il est sympa… enfin, la plupart du temps."),
   ("We finally found an apartment.", "On a enfin trouvé un appartement."),
   ("It's in June… well, I think so.", "C'est en juin… enfin, je crois.")])

C(S, "A2", "c'est-à-dire", "[idiom: that is / meaning]",
  "'That is / I mean / meaning', to clarify. As a question, C'est-à-dire ? = What do you mean?",
  [("I'm leaving in a week, that is, Monday.", "Je pars dans une semaine, c'est-à-dire lundi."),
   ("It's complicated. — Meaning?", "C'est compliqué. — C'est-à-dire ?"),
   ("He's vegan, meaning he doesn't eat any animal products.", "Il est végan, c'est-à-dire qu'il ne mange aucun produit animal."),
   ("Let's meet halfway, that is, in Lyon.", "On se retrouve à mi-chemin, c'est-à-dire à Lyon.")])

C(S, "A2", "tu vois", "[idiom: you know / you see]",
  "'You know / you see', checking that the listener follows. Tu vois ce que je veux dire ? = You know what I mean?",
  [("It's complicated, you know?", "C'est compliqué, tu vois ?"),
   ("You know what I mean?", "Tu vois ce que je veux dire ?"),
   ("You see, I told you so!", "Tu vois, je te l'avais dit !"),
   ("You know the café on the corner? It's there.", "Tu vois le café au coin ? C'est là.")])

C(S, "A2", "avoir du mal à", "[idiom: have trouble doing]",
  "avoir du mal à + infinitive = to have trouble / find it hard to do something.",
  [("I have trouble sleeping.", "J'ai du mal à dormir."),
   ("She's finding it hard to understand.", "Elle a du mal à comprendre."),
   ("I had trouble finding the house.", "J'ai eu du mal à trouver la maison."),
   ("He has a hard time getting up in the morning.", "Il a du mal à se lever le matin.")])

C(S, "A2", "se débrouiller", "[idiom: manage / get by]",
  "'To manage / get by / figure it out' on your own. Je me débrouille en français = I get by in French. Débrouille-toi = figure it out yourself.",
  [("I get by in French.", "Je me débrouille en français."),
   ("Don't worry, I'll manage.", "Ne t'inquiète pas, je vais me débrouiller."),
   ("Figure it out yourself!", "Débrouille-toi !"),
   ("She managed very well on her own.", "Elle s'est très bien débrouillée toute seule.")])

C(S, "A2", "faire exprès", "[idiom: on purpose]",
  "faire exprès = to do on purpose. Je ne l'ai pas fait exprès = I didn't mean to. C'est fait exprès = it's intentional.",
  [("Sorry, I didn't do it on purpose.", "Désolé, je ne l'ai pas fait exprès."),
   ("You're doing it on purpose!", "Tu le fais exprès !"),
   ("It's intentional.", "C'est fait exprès."),
   ("Did he do it on purpose?", "Il l'a fait exprès ?")])

C(S, "A2", "laisser tomber", "[idiom: drop it / give up / let down]",
  "'To drop / give up / forget it': Laisse tomber ! = Forget it! Also to let someone down: Il m'a laissé tomber.",
  [("Forget it, it's not important.", "Laisse tomber, ce n'est pas important."),
   ("She gave up the piano.", "Elle a laissé tomber le piano."),
   ("He let me down at the last minute.", "Il m'a laissé tomber à la dernière minute."),
   ("I give up, it's too hard.", "Je laisse tomber, c'est trop dur.")])

C(S, "A2", "il vaut mieux", "[idiom: it's better to / you'd better]",
  "il vaut mieux + infinitive = it's better to / you'd better. Also il vaut mieux que + subjunctive.",
  [("It's better to leave early.", "Il vaut mieux partir tôt."),
   ("You'd better take an umbrella.", "Il vaut mieux prendre un parapluie."),
   ("It's better not to say anything.", "Il vaut mieux ne rien dire."),
   ("It's better if you come tomorrow.", "Il vaut mieux que tu viennes demain.")])

C(S, "A2", "ça vaut le coup", "[idiom: it's worth it]",
  "'It's worth it' (= ça vaut la peine). ça vaut le coup de + infinitive. Negative: ça ne vaut pas le coup.",
  [("It's expensive, but it's worth it.", "C'est cher, mais ça vaut le coup."),
   ("Is it worth going?", "Ça vaut le coup d'y aller ?"),
   ("It's not worth it.", "Ça ne vaut pas le coup."),
   ("This museum is really worth it.", "Ce musée vaut vraiment le coup.")])

C(S, "A2", "avoir l'air", "[idiom: look / seem]",
  "avoir l'air + adjective = to look / seem: Tu as l'air fatigué. avoir l'air de + infinitive: Il a l'air d'aller bien.",
  [("You look tired.", "Tu as l'air fatigué."),
   ("This restaurant looks good.", "Ce restaurant a l'air bon."),
   ("She seems happy.", "Elle a l'air contente."),
   ("He seems to be doing well.", "Il a l'air d'aller bien.")])

C(S, "B1", "se rendre compte", "[idiom: realize]",
  "se rendre compte (de / que) = to realize. Je me suis rendu compte que… Tu te rends compte ? = Can you believe it?",
  [("I realized I'd forgotten my keys.", "Je me suis rendu compte que j'avais oublié mes clés."),
   ("Can you believe it?", "Tu te rends compte ?"),
   ("He doesn't realize how lucky he is.", "Il ne se rend pas compte de la chance qu'il a."),
   ("Do you realize what time it is?", "Tu te rends compte de l'heure qu'il est ?")])

C(S, "A2", "s'occuper de", "[idiom: take care of / handle]",
  "s'occuper de = to take care of / handle / look after. Je m'en occupe = I'll take care of it.",
  [("I'll take care of it.", "Je m'en occupe."),
   ("She looks after her little brother.", "Elle s'occupe de son petit frère."),
   ("Who's handling the reservations?", "Qui s'occupe des réservations ?"),
   ("Mind your own business!", "Occupe-toi de tes affaires !")])

C(S, "A2", "compter sur", "[idiom: count on]",
  "compter sur = to count on / rely on. Tu peux compter sur moi. Compte sur moi !",
  [("You can count on me.", "Tu peux compter sur moi."),
   ("I'm counting on you for Saturday.", "Je compte sur toi pour samedi."),
   ("Don't count on him.", "Ne compte pas sur lui."),
   ("Count on me!", "Compte sur moi !")])

C(S, "B1", "tenir à", "[idiom: care about / insist on]",
  "tenir à + person or thing = to care about / be attached to. tenir à + infinitive = to insist on. J'y tiens = it matters to me.",
  [("I really care about her.", "Je tiens beaucoup à elle."),
   ("I insist on paying.", "Je tiens à payer."),
   ("This watch? I'm very attached to it.", "Cette montre ? J'y tiens beaucoup."),
   ("She insisted on coming.", "Elle a tenu à venir.")])

C(S, "A1", "ça dépend", "[idiom: it depends]",
  "'It depends.' ça dépend de + noun / ça dépend si…",
  [("Are you coming tomorrow? — It depends.", "Tu viens demain ? — Ça dépend."),
   ("It depends on the weather.", "Ça dépend du temps."),
   ("It depends on whether I have time.", "Ça dépend si j'ai le temps."),
   ("It's up to you.", "Ça dépend de toi.")])

C(S, "A2", "avoir la flemme (de)", "[idiom: can't be bothered]",
  "Casual: avoir la flemme (de + infinitive) = can't be bothered / feel too lazy to.",
  [("I can't be bothered to cook tonight.", "J'ai la flemme de cuisiner ce soir."),
   ("Are you going to the gym? — Nah, can't be bothered.", "Tu vas à la salle ? — Non, j'ai la flemme."),
   ("He couldn't be bothered to call.", "Il a eu la flemme d'appeler."),
   ("I'm too lazy to get up.", "J'ai la flemme de me lever.")])

C(S, "A1", "pas de souci", "[idiom: no problem / no worries]",
  "'No problem / no worries.' Also: pas de problème, aucun souci.",
  [("Can you help me? — No problem!", "Tu peux m'aider ? — Pas de souci !"),
   ("Sorry for the delay. — No worries.", "Désolé pour le retard. — Pas de souci."),
   ("No problem, I'll wait.", "Pas de souci, j'attends."),
   ("Thanks! — No worries at all.", "Merci ! — Aucun souci.")])

C(S, "A2", "ça ne me dit rien / ça me dit quelque chose", "[idiom: ring a bell / feel like]",
  "Two meanings: 'doesn't ring a bell' (Son nom ne me dit rien) and 'I don't feel like it' (Sortir ce soir ? Ça ne me dit rien). ça me dit quelque chose = that rings a bell.",
  [("His name doesn't ring a bell.", "Son nom ne me dit rien."),
   ("Going out tonight? I don't really feel like it.", "Sortir ce soir ? Ça ne me dit rien."),
   ("That rings a bell.", "Ça me dit quelque chose."),
   ("Does that ring a bell?", "Ça te dit quelque chose ?")])

C(S, "A2", "ce n'est pas la peine (de)", "[idiom: no need / don't bother]",
  "'There's no need / don't bother.' ce n'est pas la peine de + infinitive. Spoken: c'est pas la peine.",
  [("There's no need to shout.", "Ce n'est pas la peine de crier."),
   ("Don't bother, I already did it.", "Ce n'est pas la peine, je l'ai déjà fait."),
   ("No need to come, I'll manage.", "Ce n'est pas la peine de venir, je vais me débrouiller."),
   ("It's not worth calling him.", "Ce n'est pas la peine de l'appeler.")])

C(S, "A1", "faire la queue", "[idiom: wait in line]",
  "faire la queue = to wait in line. il y a la queue = there's a line.",
  [("We waited in line for an hour.", "On a fait la queue pendant une heure."),
   ("There's a huge line!", "Il y a une queue énorme !"),
   ("Do I have to wait in line?", "Je dois faire la queue ?"),
   ("I hate waiting in line.", "Je déteste faire la queue.")])

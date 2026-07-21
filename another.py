items = []

def welcome():
    print("""HIHI WELCOME TO MY GAME!!! To use a command, type the word in <angle brackets> (e.g. to <move> type the word move, it's pretty self-explanatory) ANYWAY GOOD LUCK BYE!!!
\nYou wake up in a hallway you don't recognise. Odd, you ususally remember a place once you've been there.\nLooking around, you see the place is cozy yet sparsely decorated.
Blue wallpaper lines the hall, and there are a few neat flower arrangements in vases. Behind you is the front door, which you must have come in from.""")
    return(1)

def hallway_1():
    print("""In the hallway, you can see various doors, two to your left and another two to your right. Further yet, you can see a winding staircase leading up to what appears to be a second door.
\nYou can go <forward>, <left>, <right> or <back> towards the door you came in from.""")
    choice = input("Which way will you go? ")
    choice = choice.lower()
    choice = choice.strip()
    if choice == 'forward':
        return(2)
    elif choice == 'left':
        return(3)
    elif choice == 'right':
        return(4)
    elif choice == 'back':
        return (13)

def hallway_2():
    print("""Moving forward, the other two doors are on either side of you. The staircase looms above you, the second floor hallway partially visible.""")
    choice = input("Will you go <left>, <right> <back> or <up> the staircase? ")
    choice = choice.lower()
    choice = choice.strip()
    if choice == 'left':
        return(5)
    elif choice == 'right':
        return(6)
    elif choice == 'back':
        return(1)
    elif choice == 'up':
        return(7)

def kitchen_3():
    if 'pie' in items and 'coffee' in items:
        print("""You enter the kitchen. There's nothing left for you here.""")
    elif 'pie' in items:
        print("""You enter the kitchen. The pie is gone, but the coffee remains.""")
    elif 'coffee' in items:
        print("""You enter the kitchen. The coffee is gone, but the pie remains.""")
    else:
        print("""You enter the kitchen. On top of the counter, you see a steaming mug of black coffee (your favourite) next to a slice of cinnamon-butterscotch pie, something you've never had but had always been wanting to try.""")
    choice = input("""Do you <move>, <take> something, use an <item> or check your <inventory>? """)
    choice = choice.lower()
    choice = choice.strip()
    while choice != 'move':
        if choice == 'take':
            choice = input("""Do you want to take the <pie> or the <coffee>? """)
            choice = choice.lower()
            choice = choice.strip()
            if choice in items:
                print("You already have that item.")
            elif choice == 'pie':
                print("You took the pie.")
                items.append('pie')
            elif choice == 'coffee':
                print("You took the coffee")
                items.append('coffee')
        elif choice == 'item':
            choice = input("""What item would you like to use? """)
            choice = choice.lower()
            choice = choice.strip()
            if choice == 'coffee':
                if 'coffee' in items:
                    print("""You drink the coffee, enjoying the rich, warm taste. You decide to save the rest for later.""")
                else:
                    print("""You do not have that item, so you can't use it.""")
            elif choice == 'pie':
                if 'pie' in items:
                    print("""You eat part of the cinnamon pie; it's delicious!! You decide to save the rest for later.""")
                else:
                    print("""You do not have that item, so you can't use it.""")
            elif choice == 'phone':
                if 'phone' in items:
                    print("""It isn't charged, you can't use it.""")
                else:
                    print("""You do not have that item, so you can't use it.""")
            elif choice == 'i have no mouth and i must scream':
                if 'i have no mouth and i must scream' in items:
                    print("""You can't use that. HOW DARE YOU EVEN ATTEMPT TO USE THAT FOR A PURPOSE OTHER THAN READING LATER IN THE COMFORT OF YOUR HOME!\n... also, why did you bother to type all that?""")
                else:
                    print("""You do not have that item, so you can't use it.""")
            elif choice == 'key':
                if 'key' in items:
                    print("""There's nothing to unlock with it.""")
                else:
                    print("""You do not have that item, so you can't use it.""")
            else:
                print("""Buddy, that's not an item. I don't know if you typed something wrong or whatever, but you can't use that because it literally doesn't exist bro :(""")
        elif choice == 'inventory':
            print(items)
        choice = input("""Do you <move>, <take> something, use an <item> or check your <inventory>? """)
        choice.lower()
        choice.strip()
    print("""You move back into the hallway, that being your only option.""")
    return(1)
    
def living_room_4():
    print("""You go into the living room, not noticing that the TV is on. You notice a phone charger. Maybe that could be useful...?
Inside, you see a raven-haired woman, wearing a stunning white dress. Upon noticing your arrival, she stands up and moves towards you.
Before you have time to react, you feel a stab of pain in your head and your vision goes black.\nBetter luck next time. (psst psst... since you're not dead - just knocked out - you can keep your items)""")
    choice = input("Try again? <yes> or <no> ")
    choice = choice.lower()
    choice = choice.strip()
    if choice == 'yes':
        return(0)
    if choice == 'no':
        quit()
    
def storage_5():
    if 'phone' in items:
        print("""You look into the storage closet. There is nothing left for you here.""")
    else:
        print("""You open the door to find... a storage closet. How anticlimactic. Most of it is what you'd expect to find: shoes, coats, a few household items here or there.
But one thing catches your attention. Lying next to a pair of shoes is your phone. How odd.""")
    choice = input("""Do you <move>, <take> something, use an <item> or check your <inventory>? """)
    choice = choice.lower()
    choice = choice.strip()
    while choice != 'move':
        if choice == 'take':
            print("You take your phone, that being the only even remotely useful thing in the room.")
            items.append('phone')
        elif choice == 'item':
            choice = input("""What item would you like to use? """)
            choice = choice.lower()
            choice = choice.strip()
            if choice == 'coffee':
                if 'coffee' in items:
                    print("""You drink the coffee, enjoying the rich, warm taste. You decide to save the rest for later.""")
                else:
                    print("""You do not have that item, so you can't use it.""")
            elif choice == 'pie':
                if 'pie' in items:
                    print("""You eat part of the cinnamon pie; it's delicious!! You decide to save the rest for later.""")
                else:
                    print("""You do not have that item, so you can't use it.""")
            elif choice == 'phone':
                if 'phone' in items:
                    print("""It isn't charged, you can't use it.""")
                else:
                    print("""You do not have that item, so you can't use it.""")
            elif choice == 'i have no mouth and i must scream':
                if 'i have no mouth and i must scream' in items:
                    print("""You can't use that. HOW DARE YOU EVEN ATTEMPT TO USE THAT FOR A PURPOSE OTHER THAN READING LATER IN THE COMFORT OF YOUR HOME!\n... also, why did you bother to type all that?""")
                else:
                    print("""You do not have that item, so you can't use it.""")
            elif choice == 'key':
                if 'key' in items:
                    print("""There's nothing to unlock with it.""")
                else:
                    print("""You do not have that item, so you can't use it.""")
            else:
                print("""Buddy, that's not an item. I don't know if you typed something wrong or whatever, but you can't use that because it literally doesn't exist bro :(""")
        elif choice == 'inventory':
            print(items)
        choice = input("""Do you <move>, <take> something, use an <item> or check your <inventory>? """)
        choice = choice.lower()
        choice = choice.strip()
    print("""You move back into the hallway, that being your only option.""")
    return(2)

def toilet_6():
    print("""You enter the next room. It's a toilet. The tiles are a pristime white, with evr=erything arranged perfectly. Perhaps a little too prefectly.\nThere is nothing for you to do here.""")
    choice = input("""Do you <move>, <take> something, use an <item> or check your <inventory>? """)
    choice = choice.lower()
    choice = choice.strip()
    while choice != 'move':
        if choice == 'take':
            print("""What are you planning to take, the infuriatingly realistic plastic flowers?! NO.""")
        elif choice == 'item':
            choice = input("""What item would you like to use? """)
            choice = choice.lower()
            choice = choice.strip()
            if choice == 'coffee':
                if 'coffee' in items:
                    print("""You drink the coffee, enjoying the rich, warm taste. You decide to save the rest for later.""")
                else:
                    print("""You do not have that item, so you can't use it.""")
            elif choice == 'pie':
                if 'pie' in items:
                    print("""You eat part of the cinnamon pie; it's delicious!! You decide to save the rest for later.""")
                else:
                    print("""You do not have that item, so you can't use it.""")
            elif choice == 'phone':
                if 'phone' in items:
                    print("""It isn't charged, you can't use it.""")
                else:
                    print("""You do not have that item, so you can't use it.""")
            elif choice == 'i have no mouth and i must scream':
                if 'i have no mouth and i must scream' in items:
                    print("""You can't use that. HOW DARE YOU EVEN ATTEMPT TO USE THAT FOR A PURPOSE OTHER THAN READING LATER IN THE COMFORT OF YOUR HOME!\n... also, why did you bother to type all that?""")
                else:
                    print("""You do not have that item, so you can't use it.""")
            elif choice == 'key':
                if 'key' in items:
                    print("""There's nothing to unlock with it.""")
                else:
                    print("""You do not have that item, so you can't use it.""")
            else:
                print("""Buddy, that's not an item. I don't know if you typed something wrong or whatever, but you can't use that because it literally doesn't exist bro :(""")
        elif choice == 'inventory':
            print(items)
        choice = input("""Do you <move>, <take> something, use an <item> or check your <inventory>? """)
        choice = choice.lower()
        choice = choice.strip()
    print("""You move back into the hallway, that being your only option.""")
    return(2)

def stairs_7():
    print("""You go up the stairs, being careful not to make any noise. At the top is another hallway, exactly identical to the one below, with two doors on either side of you.""")
    choice = input("Do you want to go <left>, <right>, <forward> or back <down> the staircase? ")
    choice = choice.lower()
    choice = choice.strip()
    if choice == 'left':
        return(9)
    elif choice == 'right':
        return(10)
    elif choice == 'forward':
        return(8)
    elif choice == 'down':
        return(2)

def stairs_8():
    print("""You see another two doors to either side of you.""")
    choice = input("Do you want to go <left>, <right> or <back>? ")
    choice = choice.lower()
    choice = choice.strip()
    if choice == 'left':
        return(11)
    elif choice == 'right':
        return(12)
    elif choice == 'back':
        return(7)

def bedroom_9():
    print("""You move into a large room which must be the master bedroom. The room is uncannily tidy, almost clinical in a way. It reveals nothing of the owner's personality,
being somewhat sparsely furnished with a bed, bookshelf and bedside table.\nA glass of water rests on the bedside table, and the bookshelf contains only classics, all of which you've read before.
\nBefore you turn back, something on the desk catches your eye. A small safe, which requires a single digit input to open.""")
    choice = input("""Do you <move>, <take> something, use an <item>, check your <inventory> or attempt to open the <safe>? """)
    choice = choice.lower()
    choice = choice.strip()
    while choice != 'move':
        if choice == 'take':
            print("""You do not plan to steal book you've already read, and would rather not drink water from a glass someone else might've already drunk from. Disgusting.""")
        elif choice == 'item':
            choice = input("""What item would you like to use? """)
            choice = choice.lower()
            choice = choice.strip()
            if choice == 'coffee':
                if 'coffee' in items:
                    print("""You drink the coffee, enjoying the rich, warm taste. You decide to save the rest for later.""")
                else:
                    print("""You do not have that item, so you can't use it.""")
            elif choice == 'pie':
                if 'pie' in items:
                    print("""You eat part of the cinnamon pie; it's delicious!! You decide to save the rest for later.""")
                else:
                    print("""You do not have that item, so you can't use it.""")
            elif choice == 'phone':
                if 'phone' in items:
                    print("""It isn't charged, you can't use it.""")
                else:
                    print("""You do not have that item, so you can't use it.""")
            elif choice == 'i have no mouth and i must scream':
                if 'i have no mouth and i must scream' in items:
                    print("""You can't use that. HOW DARE YOU EVEN ATTEMPT TO USE THAT FOR A PURPOSE OTHER THAN READING LATER IN THE COMFORT OF YOUR HOME!\n... also, why did you bother to type all that?""")
                else:
                    print("""You do not have that item, so you can't use it.""")
            elif choice == 'key':
                if 'key' in items:
                    print("""There's nothing to unlock with it.""")
                else:
                    print("""You do not have that item, so you can't use it.""")
            else:
                print("""Buddy, that's not an item. I don't know if you typed something wrong or whatever, but you can't use that because it literally doesn't exist bro :(""")
        elif choice == 'inventory':
            print(items)
        elif choice == 'safe':
            while True:
                if 'key' in items:
                    print("""The key is gone. All that remains in the safe now is cobwebs and a long gone hope for a better future.""")
                    break
                else:
                    choice = input("What number do you try? ")
                    try:
                        choice = int(choice)
                    except:
                        print("Answer must be a number: i.e. 5")
                    if choice == 0:
                            print("""The safe springs open. Inside, you find a key, which you take.""")
                            items.append('key')
                            break
        choice = input("""Do you <move>, <take> something, use an <item>, check your <inventory> or attempt to open the <safe>? """)
        choice = choice.lower()
        choice = choice.strip()
    print("""You move back into the hallway, that being your only option.""")
    return(7)

def guest_bedroom_10():
    if 'i have no mouth and i must scream' in items:
        print("You enter tthe guest bedroom... your bedroom?")
    else:
        print("""You enter a room, judging from the size you guess that it must be a guest bedroom.
\nLooking around, you see that is is sparsely decorated, with a bed and nightstand. The bedsheets are a faded blue-grey, your favourite colour.
\nOn looking at the nightstand, you see a small gift, with a card resting on top of it. The card reads 'For You' in beautiful calligraphy. Whoever did this must have remarkably steady hands.
\nBut how did they know your name...?""")
    choice = input("Do you <move>, <take> something, use an <item> or check your <inventory>? ")
    choice = choice.lower()
    choice = choice.strip()
    while choice != 'move':
        if choice == 'take':
            if 'i have no mouth and i must scream' in items:
                print("You already have this item, don't be so greedy as to ask for a second one.")
            else:
                print("""You take the parcel, unwrapping it. Inside is...\n... a copy of 'I Have No Mouth And I Must Scream'.\nYour eyes widen in surprise: as there were only a limited number of copies printed, and the remaining ones are ridiculously expensive. You'd always wanted one but hadn't had the money to spend on it. You take it with you, not wanting to leave something so precious here.""")
                items.append('i have no mouth and i must scream')
        elif choice == 'item':
            choice = input("""What item would you like to use? """)
            choice = choice.lower()
            choice = choice.strip()
            if choice == 'coffee':
                if 'coffee' in items:
                    print("""You drink the coffee, enjoying the rich, warm taste. You decide to save the rest for later.""")
                else:
                    print("""You do not have that item, so you can't use it.""")
            elif choice == 'pie':
                if 'pie' in items:
                    print("""You eat part of the cinnamon pie; it's delicious!! You decide to save the rest for later.""")
                else:
                    print("""You do not have that item, so you can't use it.""")
            elif choice == 'phone':
                if 'phone' in items:
                    print("""It isn't charged, you can't use it.""")
                else:
                    print("""You do not have that item, so you can't use it.""")
            elif choice == 'i have no mouth and i must scream':
                if 'i have no mouth and i must scream' in items:
                    print("""You can't use that. HOW DARE YOU EVEN ATTEMPT TO USE THAT FOR A PURPOSE OTHER THAN READING LATER IN THE COMFORT OF YOUR HOME!\n... also, why did you bother to type all that?""")
                else:
                    print("""You do not have that item, so you can't use it.""")
            elif choice == 'key':
                if 'key' in items:
                    print("""There's nothing to unlock with it.""")
                else:
                    print("""You do not have that item, so you can't use it.""")
            else:
                print("""Buddy, that's not an item. I don't know if you typed something wrong or whatever, but you can't use that because it literally doesn't exist bro :(""")
        elif choice == 'inventory':
            print(items)
        choice = input("""Do you <move>, <take> something, use an <item> or check your <inventory>? """)
        choice = choice.lower()
        choice = choice.strip()
    print("""You move back into the hallway, that being your only option.""")
    return(8)
    

def bathroom_11():
    print("""You enter a neat bathroom, impersonally decorated. There's nothing special, simply a bath, toilet and a sink with a mirror above it.\nYou step closer to the sink, looking at your reflection in the mirror. Your usually voluminous white hair lays flat against your head, your bangs (which usually cover your eyes) parted to reveal your heterochromic irises, one blue and one green.\nSeeing how dishevelled you are, you take some time to wash up, turking on the tap.\nBarely a minute later, you hear someone coming up the stairs, their reflection apparing in the mirror mere moments later.\nBefore you even have time to react, a hand is placed over your mouth. In the seconds before you lose consciousness, you manage to see that your attacker is a woman with long, back hair, dressed in what looks like a wedding dress. Your vision goes first blurry, then black.\nBetter luck next time. (psst psst... since you're not dead - just knocked out - you can keep your items)""")
    choice = input("Try again? <yes> or <no> ")
    choice = choice.lower()
    choice = choice.strip()
    if choice == 'yes':
        return(0)
    elif choice == 'no':
        quit()
        
def office_12():
    print("""You enter an office. One particular item draws your attention: a lone journal resting on the desk, and the only thing that seems ever-so-slightly out of place.""")
    choice = input("Do you <move>, <take> something, use an <item>, check your <inventory> or read the <journal>? ")
    choice = choice.lower()
    choice = choice.strip()
    while choice != 'move':
        if choice == 'take':
            print("""There is nothing to take here, and you don't feel comfortable taking another person's possessions. Looking through them, though, is another matter.""")
        elif choice == 'item':
            choice = input("""What item would you like to use? """)
            choice = choice.lower()
            choice = choice.strip()
            if choice == 'coffee':
                if 'coffee' in items:
                    print("""You drink the coffee, enjoying the rich, warm taste. You decide to save the rest for later.""")
                else:
                    print("""You do not have that item, so you can't use it.""")
            elif choice == 'pie':
                if 'pie' in items:
                    print("""You eat part of the cinnamon pie; it's delicious!! You decide to save the rest for later.""")
                else:
                    print("""You do not have that item, so you can't use it.""")
            elif choice == 'phone':
                if 'phone' in items:
                    print("""It isn't charged, you can't use it.""")
                else:
                    print("""You do not have that item, so you can't use it.""")
            elif choice == 'i have no mouth and i must scream':
                if 'i have no mouth and i must scream' in items:
                    print("""You can't use that. HOW DARE YOU EVEN ATTEMPT TO USE THAT FOR A PURPOSE OTHER THAN READING LATER IN THE COMFORT OF YOUR HOME!\n... also, why did you bother to type all that?""")
                else:
                    print("""You do not have that item, so you can't use it.""")
            elif choice == 'key':
                if 'key' in items:
                    print("""There's nothing to unlock with it.""")
                else:
                    print("""You do not have that item, so you can't use it.""")
            else:
                print("""Buddy, that's not an item. I don't know if you typed something wrong or whatever, but you can't use that because it literally doesn't exist bro :(""")
        elif choice == 'inventory':
            print(items)
        elif choice == 'journal':
            choice = input("""Read entry <1>, <2>, <3>, <4>, <5>, <6>, <7>, <8>, <9> or <stop> reading? """)
            choice = choice.lower()
            choice = choice.strip()
            while choice != 'stop':
                match choice:
                    case '1':
                        print("""You read the first entry in the journal. It reads:\n'dear diary,\tim so BORED i wish i had a friend to talk to, its so lonely here.
but nobody i try to be friends with like me T-T. thats okay though, im sure ill find someone\t -jane doe'""")
                    case '2':
                        print("""You read the second entry in the journal. It reads:\n'dear diary,\ttoday i saw the most wonderful person!! theyre so cute and the seem so very sweet!
they have this fluffy white hair which i just LOVE, and these super pretty eyes. they have heterochromia: one of them is blue and the other green. their hair usually covers their eyes though :(
i saw them when the wind blew their bangs out of their face. i think im going to get to know them more\t-jane doe'""")
                    case '3':
                        print("""You read the third entry in the journal. It reads:\n'dear diary\tremember the person i saw yesterday? well im sure they99999]]ll be my friend!!
i even know their name now. its You. thats kind of a silly name. maybe their parents hated them too...? then wed have soemthing in common. they love reading, just like me.
i think well be great friends :D\t -jane doe'""")
                    case '4':
                        print("""You read the fourth entry in the journal. It reads:\n'dear diary\tYou doesnt leave their house very much so i cant see them that often :(
i think they have a job in computing or something because they work from home. it seems like its really interesting. when they go out they like to go to the cafe or library,
i might meet them there someday. i love libraries too - like my home away from home but with strangers in. well, more strangers than usual, anyway\t -jane doe'""")
                    case '5':
                        print("""You read the fifth entry in the journal. It reads:\n'dear diary\ti think You might be coming to my house, im getting it ready to have them over.
everything has to be perfect. ive bought them a book, something i dont think theyll have yet. a copy of i have no mouth and i must scream. i hear its REALLY GOOD!! and i want them to have the best.
i hope they like it\t -jane doe'""")
                    case '6':
                        print("""You read the sixth entry in the journal. It reads:\n'dear diary\tim getting myself a dress for when You comes over. i want to look my best. they deserve it,
because theyre my only friend and i LOVE them. i bought myself this pretty white piece that i like very much. i hope they like it too\t -jane doe'""")
                    case '7':
                        print("""You read the seventh entry in the journal. It reads:\n'dear diary\ti met You at their house today. they seemed happy :) i was happy to see them.
i think i want to be with them for ever and ever. it was only a short visit, i didnt want You to see me, so i left early. ill be seeing them again soon\t -jane doe'""")
                    case '8':
                        print("""You read the eigth entry in the journal. It reads:\n'dear diary\ti saw You today. we met outside their house then went to the library.
they were very nice, maybe a little too trusting but also not trusting enough. i bought them a coffee, but they refused it >:( what sort of person wont ACCEPT THE DRUGGED COFFEE I GIVE THEM.
but that was okay, because i BROKE INTO THEIR HOUSE AND KIDNAPPED THEM while they were asleep. i think everything is going to be okay :D\t -jane doe'""")
                    case '9':
                        print("""You read the ninth entry in the journal. It reads:\n'dear diary\tits You's first day in the house. i feel bad for leaving them on the floor like that,
but theyre a light sleeper and im quite weak so i was scared of dropping and waking them. its the first one i havent drugged, thats ANNOYING. but im happpy to be their friend.
YIPPEE!!! i think ill ask them to marry me, i want them to be my spouse SO SO MUCH. but if they say no... lets not think about that. i dont want them to end up like the others.
because I LOVE THEM and thta would make me sad D:\t -jane doe'""")
                choice = input("""Read entry <1>, <2>, <3>, <4>, <5>, <6>, <7>, <8>, <9> or <stop> reading? """)
                choice = choice.lower()
                choice = choice.strip()
            print("... what a curious person..")
        choice = input("""Do you <move>, <take> something, use an <item>, check your <inventory> or read the <journal>? """)
        choice = choice.lower()
        choice = choice.strip()
    print("""You move back into the hallway, that being your only option.""")
    return(8)

def front_door_13():
    print("""You turn to what has to be the front door.\nYou try the handle. It's locked. You don't know why that surprises you, it really shouldn't.""")
    if 'key' in items:
        choice = input("Do you wish to use the key? <yes> or <no> WARNING: once you use the key, you cannot return to the house, so make sure you've done everything you want to, capiche? ")
        choice = choice.lower()
        choice = choice.strip()
        if choice == 'yes':
            return(14)
        elif choice == 'no':
            return(1)
    else:
        print("""You turn back. There's no way to escape this accursed place yet. You got this!!""")
        return(1)
    

def outside_14():
    print("""You exit the house, taking in gasps of the crisp outside air.\nTaking in the view from outside, you see a woman in the living room.
The living room window is open: you could get in if you cause a distraction.\nNearby, you see a large rock. You throw it will all your might at one of the upstairs windows, causing it to shatter.
The woman leaves, going to inspect the noise.""")
    choice = input("Go inside? <yes> or <no> ")
    choice = choice.lower()
    choice = choice.strip()
    while choice != 'yes':
        print("You should make the most of the opportunity by going inside.")
        choice = input("Go inside? <yes> or <no>")
        choice = choice.lower()
        choice = choice.strip()
    print("You climb in through the living rooom door.")
    return(15)
    
def real_living_room_15():
    print("""You enter the living room. The TV is still on, playing some true crime documentary or other about an uncaught serial murderer. Nothing you're interested in.
Looking around, you can only see one truly useful thing: a phone charger...""")
    choice = input("Look for your phone? <yes> or <no> ")
    choice = choice.lower()
    choice = choice.strip()
    while choice != 'yes':
        print("You should look for your phone.")
        choice = input("Look for your phone? <yes> or <no> ")
        choice = choice.lower()
        choice = choice.strip()
    if 'phone' in items:
        return(17)
    else:
        return(16)

def bad_end_16():
    print("""... but searching your pockets, you fail to find your phone. Unable to do anything, you wait in fear as footsteps approach your location.
\nThe door creaks open, reveling your captor. A woman, relatively pretty, with long, jet black hair and wearing a stunning white dress... a wedding dress...?
Something on the TV catchhes your eye, a slightly blurry picture of the uncaught serial killer.\nIt's her. You were taken here to be her victim.
You see the glint of a cleaver as she springs towards you, easily pinning you to the floor.\nJane Doe: "I'm sorry... You." Then pain. Sharp, searing pain as you're stabbed over and over.
Your vision goes black: it seems your journey ends here.\nHey.. maybe look around a little more next time? You might find the item you were missing.""")
    choice = input("Try again? <yes> or <no> ")
    choice = choice.lower()
    choice = choice.strip()
    if choice == 'yes':
        items.clear()
        return(0)
    elif choice == 'no':
        quit()

def good_end_17():
    print("""... you find your phone buried in a pocket. You quichly plug it in.\nAs soon as it's charged enough to use, you call the police, hurriedly explaining your situation.
\nHearing whoever trapped you here approaching, you hide outside the house, praying you're not found. The police quickly arrive, and apprehend your captor, a pretty woman with long,
jet black hair wearing a wedding dress. You're later informed that she is an infamous serial killer by the alias of Jane Doe, her real name unknown. Over the years, she kidnapped various people and
likely put them in the same situation as you. But you, You? You're special. The only one lucky enough to see another day. You think that's enough adventure for now.\nBut... maybe you want to go back?
Look for another ending? Discover any secrets? Or maybe you've seen it all, and you just want to leave. That's okay too. Hope you enjoyed my gane :)""")
    choice = input("Try again? <yes> or <no> ")
    choice = choice.lower()
    choice = choice.strip()
    if choice == 'yes':
        items.clear()
        return(0)
    elif choice == 'no':
        quit()

current_room = 0
while True:
    if current_room == 0:
        current_room = welcome()
    if current_room == 1:
        current_room = hallway_1()
    if current_room == 2:
        current_room = hallway_2()
    if current_room == 3:
        current_room = kitchen_3()
    if current_room == 4:
        current_room = living_room_4()
    if current_room == 5:
        current_room = storage_5()
    if current_room == 6:
        current_room = toilet_6()
    if current_room == 7:
        current_room = stairs_7()
    if current_room == 8:
        current_room = stairs_8()
    if current_room == 9:
        current_room = bedroom_9()
    if current_room == 10:
        current_room = guest_bedroom_10()
    if current_room == 11:
        current_room = bathroom_11()
    if current_room == 12:
        current_room = office_12()
    if current_room == 13:
        current_room = front_door_13()
    if current_room == 14:
        current_room = outside_14()
    if current_room == 15:
        current_room = real_living_room_15()
    if current_room == 16:
        current_room = bad_end_16()
    if current_room == 17:
        current_room = good_end_17()

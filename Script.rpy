# The script of the game goes in this file.

# Declare characyers used by this game. The color argument colorizes the 
# name of the character.

# The game starts here.
game/Script.rpy
define b = Character("Troll", color="#09139b")

label start:     
    python:
        name = renpy.input("What's your name?")
        name = name.strip() or "Tara" 
    define a = Character(["name"], color="#18392B")                                              
    scene bg bedroom
    show girl normal
    a "I\'m so tired. This science project is taking me foreverrrrr"
    "{i}Shuffling in the background.{/i}"
    show girl scared
    a "What was that?!"

    menu:
        "Investigate it":
            scene tunnel with fade
            show girl surprised
            a "It's a cave!"
            show Tara normal
            a "There are two tunnels"
            jump tunnel
        "Don't investigate":
            "{i}[name] goes to sleep{/i}"
            "{i}The noise gets louder{/i}"
            "{i}She gets attacked in her sleep{/i}"
            hide girl with dissolve
            jump game_over

    label game_over:
        scene bg black with dissolve
        "Game over"
        jump start

    label tunnel:
        menu:
            "Left tunnel":
                jump left_tunnel
            "Right tunnel":
                jump right_tunnel

    label left_tunnel:
        scene caveB with fade
        show girl scared at left with vjump
        show spider at right with rightmovein
        a "Ahhh, there's a giant spider!"
        menu:
            "Fight the spider":
                show girl happy
                "{i}Kills spider{/i}"
            "Back out":
                jump tunnel
    
    label right_tunnel:
        scene caveB with fade
        show girl normal at left with leftmovein
        a "It's an empty cave"
        menu:
            "Keep going":
                hide girl normal with rightmoveout
                jump troll_convo
            "Go back":
                hide girl with leftmoveout
                jump tunnel
    
    label troll_convo:
        scene cave A with fade
        show girl normal at left with leftmovein
        show Troll at right with rightmovein
        b "..."
        a "What are you?"
        b "What does it look like?"
        menu:
            "A hideous little goblin.":
                b "How dare you insult me!"
                a "I\'m just answering your question."
                b "{i}offended{/i}"
                a "Where even am I?"
            "I don\'t know.":
                b "I\'m the prince of the underworlds"
                a "ok...?"
                b "ugh. Are you lost?"
                a "yeah, where am I?"

    b "I\'ll help you if you give me 3 diamonds"
    a "What?! Diamonds?? Where do I find those?"
    b "I don\'t know, but I need them if you want help. {i}leaves{/i}"
    "{i}Tara continues deeper into the cave"
    show girl surprised with vjump
    a "Bats!"
    menu:
        "Run away":
            show girl scared at left with moveinleft
            a "Why were there so many??"
            hide girl with dissolve with moveoutright
            show girl excited at left with moveinleft
            show diamonds at right with fade
            a "Diamonds! There are exactly 3!"
            show diammonds at left
            a "{i}runs back to look for the troll{/i}"
        "Fight them":
            a "{i}Gets bitten and gets an infection. [name] faints and falls on the cave floor."
            jump game_over
    a "I found them! Here, now help me!"
    b "shinyyy"
    a " Hey!!"
    b "oh you\'re still here. Ok fine, follow the tunnel to the right, then back around, around the corner, over the stream, then you\'ll find the answer. Good luck, I guess. {i}leaves{/i}"
    a "What..."
    "{i}Tara follows the troll\'s instructions{/i}"
    "{i}She finds a portal at the end and goes through it. She entered beneath the surface and never finished her science project{/i}"






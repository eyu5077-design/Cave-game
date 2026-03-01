define b = Character("Troll", color="#000fe8")

label start:     
    python:
        name = renpy.input("What's your name?")
        name = name.strip() or "Tara" 
    define a = Character("[name]", color="#02a863")                                              
    scene bedroom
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
            show girl normal
            a "There are two tunnels"
            jump tunnel
        "Don't investigate":
            scene bg black with fade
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
        scene tunnel
        show girl surprised
        menu:
            "Left tunnel":
                jump left_tunnel
            "Right tunnel":
                jump right_tunnel

    label left_tunnel:
        scene cave b with fade 
        show spider at right 
        show girl scared at left
        a "Ahhh, there's a giant spider!"
        menu:
            "Fight the spider":
                scene cave b
                show girl happy at center
                "{i}Kills spider{/i}"
            "Back out":
                jump tunnel
    
    label right_tunnel:
        scene cave b with fade
        show girl normal at left 
        a "It's an empty cave"
        menu:
            "Keep going":
                hide girl normal 
                jump troll_convo
            "Go back":
                hide girl 
                jump tunnel
    
    label troll_convo:
        scene cave a with fade
        show girl normal at left 
        show troll at right 
        b "..."
        a "What are you?"
        b "What does it look like?"
        menu:
            "A hideous little goblin.":
                b "How dare you insult me!"
                a "I\'m just answering your question."
                b "{i}(offended){/i}"
                a "Where even am I?"
            "I don\'t know.":
                b "I\'m the prince of the underworlds"
                a "ok...?"
                b "ugh. Are you lost?"
                a "yeah, where am I?"

    b "I\'ll help you if you give me 3 diamonds"
    a "What?! Diamonds?? Where do I find those?"
    b "I don\'t know, but I need them if you want help. {i}(leaves){/i}"
    hide troll with fade
    "{i}[name] continues deeper into the cave"
    scene cave b with fade
    show girl surprised at left
    show bat
    a "Bats!"
    menu:
        "Run away":
            scene cave a 
            hide bat
            show girl scared at left 
            a "Why were there so many??"
            hide girl with dissolve 
            show girl excited at left 
            show diamonds at right 
            a "Diamonds! There are exactly 3!"
            show girl at right
            a "{i}runs back to look for the troll{/i}"
        "Fight them":
            a "{i}Gets bitten and gets an infection. [name] faints and falls on the cave floor."
            jump game_over
    show girl normal flip at right
    show diamonds at right
    show troll flip at left
    a "I found them! Here, now help me!"
    show diamonds at left
    b "shinyyy"
    a " Hey!!"
    b "oh you\'re still here. Ok fine, follow the tunnel to the right, then back around, around the corner, over the stream, then you\'ll find the answer. Good luck, I guess. {i}leaves{/i}"
    a "What..."
    hide girl with dissolve
    scene bg black
    "{i}[name] follows the troll\'s instructions{/i}"
    "{i}She finds a portal at the end and goes through it. She entered beneath the surface and never finished her science project{/i}"
    "Game over"





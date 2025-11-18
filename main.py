import sys


def exit(): 
    print("fin del programa")
    sys.exit(0)

def TODO():
    pass

menu_list = [
    {
        "header":"Agregar asuario",
        "func": TODO
    },
    {
        "header":"Eliminar usuario",
        "func": TODO
    },
    {
        "header":"actualizar usuario",
        "func": TODO
    },
    {
        "header":"Buscar usuario",
        "func": TODO
    },
    {
        "header": "Salir del programa",
        "func": exit
    }
]



def init_menu(menu_list: list, len_menu = len(menu_list)):
    import colorama, os, msvcrt

    colorama.init(autoreset=True)

    keys_arrow = {
        b"H": lambda x: x-1,
        b"P": lambda x:  x+1
    }

    keys_pressed = {
        b"\xe0": lambda x, y: keys_arrow[x](y),
    }

    row = 1
    os.system("cls")
    while True:
                
        sys.stdout.write(f'\033[{1};{0}H')

        for n, item in enumerate(menu_list):
            print(f'\r[{n+1}] {item["header"]}   ')
            
        sys.stdout.write(f'\033[{row};{0}H')
        print(f"{colorama.Fore.GREEN} > {row} {menu_list[row-1]["header"]} <")

        key_pressed = msvcrt.getch()
        if key_pressed == b"\r": menu_list[row-1]["func"]()

        second_code = msvcrt.getch() 
        if key_pressed in keys_pressed:
            row = keys_pressed[key_pressed](second_code, row)
        row = min(len_menu, max(1, row))


init_menu(menu_list=menu_list)
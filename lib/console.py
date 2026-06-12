import os
import subprocess
from typing import Any, Literal, overload

import readchar
import rich

PrintType = Literal['default', 'success', 'error', 'warning', 'info', 'list', 'title', 'title-form']

_PRINT_TYPE: dict[PrintType, str] = {
	'default': '{}',

	'success': '[green][*][/green] {}',
	'error': '[red][*][/red] {}',
	'warning': '[yellow][*][/yellow] {}',
	'info': '[blue][*][/blue] {}',

    'list': '[cyan]-[/cyan] {}',

    'title': '_____ {} _____',
    'title-form': '_____ {} ([orange1]required[/orange1]) _____',
}

@overload
def print(message: str, *, type: PrintType = 'default', start: bool = False, end: bool = False): ...
@overload
def print(message: list[str], *, type: PrintType = 'default', start: bool = False, end: bool = False): ...
@overload
def print(type: PrintType, message: str, *, start: bool = False, end: bool = False): ...
@overload
def print(type: PrintType, message: list[str], *, start: bool = False, end: bool = False): ...

def print(*args: PrintType | str | list[str], start: bool = False, end: bool = False):
    match len(args):
        case 1:
            type = 'default'
            message = args[0]
        case 2:
            type = args[0]
            message = args[1]
        case _:
            print('', start=start, end=end)
            return

    if not isinstance(type, str) or type not in _PRINT_TYPE:
        type = 'default'

    if start:
        rich.print()

    if isinstance(message, list):
        for line in message:
            rich.print(_PRINT_TYPE[type].format(line))
    else:
        rich.print(_PRINT_TYPE[type].format(message))

    if end:
        rich.print()

def form_field(no: int, name: str, *, value: Any | None = None, required: bool = False, start: bool = False, end: bool = False):
    message = f'{no}. '

    if required:
        message += '[orange1]{}[/orange1] : '.format(name)
    else:
        message += '{} : '.format(name)

    if not value:
        message += '[red]Not set[/red]'
    elif str(value).isprintable():
        message += f'[green]{value}[/green]'
    else:
        message += f'[green]{str(value).encode("unicode_escape").decode()}[/green]'
    
    if start:
        rich.print()

    rich.print(message)

    if end:
        rich.print()

def conditional_print(errors: list[tuple[bool, PrintType, str | list[str]]], *, start: bool = False, end: bool = False, pause_on_any: bool | str = False):
    is_start_printed = False
    is_any_true = False

    for is_true, type, message in errors:
        if not is_true:
            continue

        is_any_true = True

        if start and not is_start_printed:
            rich.print()
            is_start_printed = True

        if not isinstance(message, (str, list)):
            print('')

        if isinstance(message, str):
            print(type, message)
        elif isinstance(message, list):
            print(type, message)
    
    if pause_on_any and is_any_true:
        if isinstance(pause_on_any, str):
            pause(pause_on_any)
        else:
            pause()

    if end and is_any_true:
        rich.print()

    return is_any_true

def clear():
    subprocess.call('cls' if os.name == 'nt' else 'clear', shell=True)

def pause(message: str = 'Press any key to continue . . .'):
    rich.print()
    rich.print(message)
    readchar.readkey()
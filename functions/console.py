from config import IMAGE_PATHS
from functions.steganography import f


def choose_mode():
    '''
    Эта функция возвращает переменную mode(режим работы)
    '''
    mode = ''
    while mode not in IMAGE_PATHS:
        mode = input('\n'
                     '1 - test mode\n'
                     '2 - operating mode\n'
                     'choose mode: ')
    return mode


def menu():
    '''
    Эта функция выводит меню, в котором пользователь выбирает функции для
    работы с изображением.
    '''

    tmp = ''
    while tmp != '1' and tmp != '2' and tmp != '3' and tmp != '4' and tmp != '5' and tmp != '6':
        tmp = input('\n'
                    '1 - write message to encode\n'
                    '2 - encode message in image\n'
                    '3 - decode message from image\n'
                    '4 - show RGB histograms\n'
                    '5 - show image\n'
                    '6 - exit\n'
                    'choose function: ')
    return tmp


def take_message():
    '''
    Эта функция считывает сообщение, введённое пользователем, а также возвращает его в двоичном виде в виде строки
    '''
    message = input('\n'
                    'Input your message: ')
    fl = 1
    while fl == 1:
        text_2 = ''
        for i in message:
            if len(i.encode('utf-8')) > 2:
                fl = 1
                break
            else:
                text_2 += f(i)
                fl = 0
        if fl == 1:
            print('uncorrected symbols')
            message = input('\n'
                            'Input your message: ')
    return text_2

from PIL import Image
from matplotlib import pyplot as plt


def show_rgb_histograms(im):
    '''
    Эта функция выводит гистограммы для каждого канала изображения
    '''
    # Pillow возвращает по 256 значений для каждого канала в порядке R, G, B.
    counts = im.histogram()
    channels = [('R', 'red'), ('G', 'green'), ('B', 'blue')]

    fig, axes = plt.subplots(3, 1, figsize=(9, 7), sharex=True)

    for index, (channel, color) in enumerate(channels):
        start = index * 256
        ax = axes[index]
        ax.bar(range(256), counts[start:start + 256], width=1, color=color)
        ax.set_title(f'Канал {channel}')
        ax.set_ylabel('Число пикселей')
        ax.set_xlim(-0.5, 255.5)

    axes[-1].set_xlabel('Интенсивность (0–255)')
    fig.tight_layout()
    plt.show()


def show_image(path1, path1_with_shifr):
    '''
    Эта функция выводит изображение на экран
    '''
    tmp = ''
    while tmp != '1' and tmp != '2':
        tmp = input('\n'
                    '1 - show initial image\n'
                    '2 - show image with message\n'
                    'choose function: ')
    if tmp == '1':
        im = Image.open(path1)
        im.show()
    else:
        im = Image.open(path1_with_shifr)
        im.show()


def show_gistogram(path1, path1_with_shifr):
    '''
    Эта функция выводит гистограммы для каждого канала изображения
    '''
    tmp = ''
    while tmp != '1' and tmp != '2':
        tmp = input('\n'
                    '1 - show histogram of initial image\n'
                    '2 - show histogram of image with message\n'
                    'choose function: ')
    if tmp == '1':
        im = Image.open(path1)
        show_rgb_histograms(im)
    else:
        im = Image.open(path1_with_shifr)
        show_rgb_histograms(im)
    

def choose_mode():
    '''
    Эта функция возвращает переменную mode(режим работы)
    '''
    mode = ''
    while mode != '1' and mode != '2':
        mode = input('\n'
                     '1 - test mode\n'
                     '2 - operating mode\n'
                     'choose mode: ')
    return mode


def get_path(mode):
    '''
    Эта функция возвращает путь к изображению, в зависимости от режима работы,
    а также сохраняет пользовательское изображение(если есть).
    '''
    if mode == '1':
        path = 'test_images/Mona_Lisa.jpg'
    else:
        fl = 0
        while fl == 0:
            try:
                path = input('\n'
                             'Enter path of image: ')
                im = Image.open(path).convert("RGB")
            except:
                print('Invalid path')
            else:  # в этой конструкции else выполняется, когда не произошло ошибки в try
                fl = 1
        im.save("user_images/Image.png")
    return path


#здесь используется конструкция try-except.
def choose_image():
    '''
    Эта функция возвращает переменную, хранящую информацию о загруженном изображении
    '''

    im = Image.open(path_to_image).convert("RGB")

    return im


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
    
        

def f(i):
    '''
    Эта функция принимает символ, возвращает его в двоичном виде(строка) со значащими нулями
    '''
    size = len(i.encode('utf-8')) #сколько байт занимает 1 символ
    tmp = bin(ord(i))[2:]
    tmp = '0'*(8*size-len(tmp)) + tmp #добавляем значащие нули, у каждого символа своя длинна в 2сс
    #если в начале 0, то символ занимает 1 байт, если 1, то 2 байта
    if size == 2:
        tmp = '1' + tmp[1:]
    return tmp


#то же самое, только здесь на вход идут числа
def g(i):
    '''
    Эта функция принимает число, возвращает его в двоичном виде(строка) со значащими нулями
    '''
    tmp = bin(i)[2:]
    tmp = '0'*(8-len(tmp)) + tmp
    return tmp


def h(k, text_2, T):
    '''
    Эта вспомогательная ф-ция для записывания битов в цветовые каналы
    '''
    text_len = len(text_2)
    if k < text_len:
        if T[-1] != text_2[k]:
            if T[-1] == '0':
                T = T[:-1] + '1'
            else:
                T = T[:-1] + '0'
        k += 1
    return [k, T]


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


def encoder(im, arr, text_2, mode):
    '''
    Эта функция принимает картинку, закодированное сообщение в двоичном виде, и режим работы,
    при выполнении кодирует сообщение в изображение, ничего не возвращает, но выводит ключ
    для декодирования
    '''

    x, y = im.size
    k = 0  # идёт по строке из 0 и 1
    for i in range(x):
        for j in range(y):
            R, G, B = arr[i, j]

            R = g(R)
            G = g(G)
            B = g(B)

            k, R = h(k, text_2, R)
            k, G = h(k, text_2, G)
            k, B = h(k, text_2, B)

            arr[i, j] = int(R, 2), int(G, 2), int(B, 2)
    print('\nFile saved in project directory')
    if mode == '1':
        im.save(
            "test_images/Mona_Lisa_shifr.png")  # сохраняй в png, чтобы избежать сжатия, а следовательно неправильной интерпретации
    else:
        im.save(
            "user_images/Image_with_shifr.png")
    return len(text_2)  


def decoder(im, arr, text_len):
    '''
    Эта функция принимает режим работы(mode), при вызове декобирует сообщение
    в изображении, ничего не возвращает
    '''
  
    x, y = im.size
    ans = []  # сюда помещаем каждый символ в 2сс
    ans_2 = ''  # переводятся в привычные символы
    k = 0
    tmp = ''  # сюда считываются столько единиц и нулей, сколько введено
    for i in range(x):
        for j in range(y):
            R, G, B = arr[i, j]
            R = g(R)
            G = g(G)
            B = g(B)

            if k < text_len:
                tmp += R[-1]
                k += 1
            if k < text_len:
                tmp += G[-1]
                k += 1
            if k < text_len:
                tmp += B[-1]
                k += 1

    while len(tmp) > 0:
        if tmp[0] == '0':
            ans.append(tmp[:8])
            tmp = tmp[8:]
            continue
        if tmp[0] == '1':
            ans.append(tmp[:16])
            tmp = tmp[16:]

    for i in ans:
        i = '0' + i[1:]
        ans_2 += chr(int(i, 2))
    print()
    print("Message in image:", ans_2)


#главная часть, вызов всех ф-ций
path_to_test_image = 'test_images/Mona_Lisa.jpg'
path_to_test_image_with_shifr = 'test_images/Mona_Lisa_shifr.png'

path_to_user_image = 'user_images/Image.png'
path_to_user_image_with_shifr = 'user_images/Image_with_shifr.png'


mode = choose_mode()
path_to_image = get_path(mode)
im = choose_image()

arr = im.load()
text_2 = ''
exit = 0
flag_encoder = 0
key_to_decode = -1

while exit == 0:
    choose_function = menu()
    if choose_function == '1':
        text_2 = take_message()
    elif choose_function == '2' and text_2 != '':
        key_to_decode = encoder(im, arr, text_2, mode)
        flag_encoder = 1
    elif choose_function == '3' and text_2 != '' and flag_encoder == 1:
        decoder(im, arr, key_to_decode)
    elif choose_function == '4' and flag_encoder == 1:
        if mode == '1':
            show_gistogram(path_to_test_image, path_to_test_image_with_shifr)
        else:
            show_gistogram(path_to_user_image, path_to_user_image_with_shifr)
    elif choose_function == '5' and flag_encoder == 1:
        if mode == '1':
            show_image(path_to_test_image, path_to_test_image_with_shifr)
        else:
            show_image(path_to_user_image, path_to_user_image_with_shifr)
    elif choose_function == '6':
        exit = 1


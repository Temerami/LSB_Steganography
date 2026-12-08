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


def encoder(im, arr, text_2, output_path):
    '''
    Записывает биты сообщения в изображение и возвращает их количество.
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
    # Сохраняем в PNG без потерь, чтобы значения младших битов не изменились.
    im.save(output_path)
    print('\nFile saved in project directory')
    return len(text_2)


def decoder(im, arr, text_len):
    '''
    Считывает заданное количество битов из изображения и выводит сообщение.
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

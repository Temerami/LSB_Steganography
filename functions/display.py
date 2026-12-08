from PIL import Image
from matplotlib import pyplot as plt

from config import HISTOGRAM_BINS, HISTOGRAM_SIZE, RGB_CHANNELS
from functions.image_io import choose_image


def show_rgb_histograms(im):
    '''
    Эта функция выводит гистограммы для каждого канала изображения
    '''
    # Pillow возвращает по 256 значений для каждого канала в порядке R, G, B.
    counts = im.histogram()

    fig, axes = plt.subplots(len(RGB_CHANNELS), 1, figsize=HISTOGRAM_SIZE, sharex=True)

    for index, (channel, color) in enumerate(RGB_CHANNELS):
        start = index * HISTOGRAM_BINS
        ax = axes[index]
        ax.bar(range(HISTOGRAM_BINS), counts[start:start + HISTOGRAM_BINS], width=1, color=color)
        ax.set_title(f'Канал {channel}')
        ax.set_ylabel('Число пикселей')
        ax.set_xlim(-0.5, HISTOGRAM_BINS - 0.5)

    axes[-1].set_xlabel(f'Интенсивность (0–{HISTOGRAM_BINS - 1})')
    fig.tight_layout()
    plt.show()


def show_image(original_path, encoded_path):
    """Выводит выбранное изображение на экран."""
    choice = ''
    while choice not in ('1', '2'):
        choice = input('\n'
                       '1 - show initial image\n'
                       '2 - show image with message\n'
                       'choose function: ')
    path = original_path if choice == '1' else encoded_path
    with Image.open(path) as image:
        image.show()


def show_histogram(original_path, encoded_path):
    """Выводит гистограммы RGB для выбранного изображения."""
    choice = ''
    while choice not in ('1', '2'):
        choice = input('\n'
                       '1 - show histogram of initial image\n'
                       '2 - show histogram of image with message\n'
                       'choose function: ')
    path = original_path if choice == '1' else encoded_path
    with choose_image(path) as image:
        show_rgb_histograms(image)

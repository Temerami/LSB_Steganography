from config import IMAGE_PATHS
from functions.console import choose_mode, menu, take_message
from functions.display import show_histogram, show_image
from functions.image_io import choose_image, get_path
from functions.steganography import decoder, encoder


# Главная часть, вызов всех функций.
def main():
    mode = choose_mode()
    original_path = get_path(mode)
    _, encoded_path = IMAGE_PATHS[mode]

    image = choose_image(original_path)
    pixels = image.load()
    message_bits = ''
    key_to_decode = None

    while True:
        action = menu()
        if action == '1':
            message_bits = take_message()
        elif action == '2' and message_bits:
            key_to_decode = encoder(image, pixels, message_bits, encoded_path)
        elif action == '3' and key_to_decode is not None:
            decoder(image, pixels, key_to_decode)
        elif action == '4' and key_to_decode is not None:
            show_histogram(original_path, encoded_path)
        elif action == '5' and key_to_decode is not None:
            show_image(original_path, encoded_path)
        elif action == '6':
            return


if __name__ == '__main__':
    main()

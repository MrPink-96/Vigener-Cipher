import os
import chardet

# Функция для чтения файла с автоматическим определением кодировки
def auto_encoding(raw_data):
    result = chardet.detect(raw_data)
    return result['encoding'] if result['encoding'] else 'utf-8'

# Функция для шифрования данных
def vigenere_encrypt(data, key):
    encrypted = bytearray()
    key_len = len(key)
    for i in range(len(data)):
        encrypted.append((data[i] + key[i % key_len]) % 256)
    return bytes(encrypted)

# Функция для расшифровки данных
def vigenere_decrypt(data, key):
    decrypted = bytearray()
    key_len = len(key)
    for i in range(len(data)):
        decrypted.append((data[i] - key[i % key_len]) % 256)
    return bytes(decrypted)

# Функция для шифрования файла
def encrypt_file(encrptDlg):
    try:
        if encrptDlg.message_file_radio.isChecked():
            filename = encrptDlg.TextName
            extension = filename.split('.')[-1]  # Расширение файла
            if len(extension) > 10:
                return "Превышено допустимое количество символов для расширения."

            with open(filename, 'rb') as file:
                data = file.read()
        else:
            extension = "txt"
            data = encrptDlg.text_input.toPlainText().encode('utf-8')

        extension = extension.ljust(10, '\0')  # Дополняем до 10 символов
        extension = extension.encode('utf-8')

        key = encrptDlg.password_input.text().encode('utf-8')
        encrypted = vigenere_encrypt(data, key)
        encrypted = extension + encrypted

        new_filename = encrptDlg.SaveFileName

        with open(new_filename, 'wb') as file:
            file.write(encrypted)

    except Exception:
        return "Невозможно зашировать!"


# Функция для расшифровки файла
def decrypt_file(DcrptDlg):
    try:
        filename = DcrptDlg.TextName
        if not filename.endswith('.enc'):
            print("Файл не имеет расширение .enc, расшифровка невозможна")
            return [False, "Файл не имеет расширение .enc, расшифровка невозможна"]

        # Открываем зашифрованный файл
        with open(filename, 'rb') as file:
            encrypted = file.read()

        extension = encrypted[:10]
        extension = extension.decode('utf-8').rstrip('\0')
        if not extension.isalnum():
            return [False, "Некорректное расширение файла!"]

        key = DcrptDlg.password_input.text().encode('utf-8')

        decrypted = vigenere_decrypt(encrypted[10:], key)

        data = decrypted

        return [True, data, extension]

    except Exception:
        return [False, "Невозможно расшифровать!"]



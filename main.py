from pprint import pprint
import csv
import re

with open("phonebook_raw.csv", encoding="utf-8") as f:
    rows = csv.reader(f, delimiter=",")
    contacts_list = list(rows)

new_contacts_list = [] # создаем пустой
headers = contacts_list[0] # вынимаем заголовки табличек
new_contacts_list.append(headers) # заполняем заголовками табличек
unique_contacts_list = {}

# начинаем с 1 позиции (так как в нулевой находятся заголовки табличек)
for contact in contacts_list[1:]:
    names = " ".join(contact[:3])
    names_pattern = r'^(\w+)\s+(\w+)(?:\s+(\w+))?' # регулярка для ФИО
    match = re.match(names_pattern, names)
    if match:
        lastname = match.group(1) # присваиваем фамилию
        firstname = match.group(2) # присваиваем имя
        surname = match.group(3) # присваиваем отчество

    phone = contact[5] # вынимаем все номера телефонов
    if phone:
        phone_pattern = r"(\+7|8)[\s\-]*\(?(\d{3})\)?[\s\-]*(\d{3})[\s\-]?(\d{2})[\s\-]*(\d{2})" # регулярка для тлф
        add_pattern = r'доб\.?\s*(\d+)' # для добавочного
        phone_match = re.search(phone_pattern, phone)
        if phone_match:
            formatted_phone = (f'+7({phone_match.group(2)}){phone_match.group(3)}-{phone_match.group(4)}-'
                               f'{phone_match.group(5)}') # собираем верный формат тлф по кусочкам
            additional_match = re.search(add_pattern, phone)
            if additional_match:
                formatted_phone += f' доб.{additional_match.group(1)}' # форматируем с добавочным
            phone = formatted_phone

    new_contact = [lastname, firstname, surname]
    new_contact.extend(contact[3:5])
    new_contact.append(phone)
    if len(contact) > 6:
        new_contact.append(contact[6]) # добавляем почту

    # фильтруем дубликаты
    key = (lastname, firstname)
    if key not in unique_contacts_list:
        unique_contacts_list[key] = new_contact
        new_contacts_list.append(new_contact)


with open("phonebook.csv", "w", encoding="utf-8", newline='') as f:
  datawriter = csv.writer(f, delimiter=',')
  datawriter.writerows(new_contacts_list)
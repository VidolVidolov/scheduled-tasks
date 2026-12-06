import datetime
import random
import smtplib
import os
import pandas

today_date = datetime.datetime.today().date()
EMAIL = os.environ.get("MY_EMAIL")
PASSWORD = os.environ.get("MY_PASSWORD")


def send_birthday_mails():
    try:
        people_from_csv = pandas.read_csv("birthdays.csv")
        people_with_birthdays = [row for row in people_from_csv.itertuples() if
                                 row.month == today_date.month and row.day == today_date.day]
        for person in people_with_birthdays:
            send_mail(person)
    except FileNotFoundError:
        print("File not found")


def send_mail(person_info):
    random_template = random.randint(1, 3)

    try:
        with open(f"letter_templates/letter_{random_template}.txt") as template_file:
            filled_mail = template_file.read().replace("[NAME]", person_info.name)
    except FileNotFoundError:
        print("File not found")
    else:
        try:
            with smtplib.SMTP("smtp.gmail.com", 587) as connection:
                connection.starttls()
                connection.login(EMAIL, PASSWORD)
                connection.sendmail(EMAIL, person_info.email, msg=f"Subject: Happy Birthday!\n\n{filled_mail}")
        except:
            print("Something went wrong with sending the email...")


send_birthday_mails()




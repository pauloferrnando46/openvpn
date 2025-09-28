import csv
import os

def create_mail_merge():
    # Ensure the output directory exists
    if not os.path.exists('output'):
        os.makedirs('output')
    """
    Reads contact data and a letter template, then generates
    personalized letters.
    """
    try:
        with open('templates/letter_template.txt', 'r') as template_file:
            template = template_file.read()
    except FileNotFoundError:
        print("Error: letter_template.txt not found in the templates directory.")
        return

    try:
        with open('data/contacts.csv', 'r') as contacts_file:
            reader = csv.DictReader(contacts_file)
            for contact in reader:
                name = contact.get('name')
                email = contact.get('email')
                address = contact.get('address')

                if not all([name, email, address]):
                    print(f"Skipping row due to missing data: {contact}")
                    continue

                personalized_letter = template.replace('[name]', name)
                personalized_letter = personalized_letter.replace('[email]', email)
                personalized_letter = personalized_letter.replace('[address]', address)

                # Sanitize the name for the filename
                safe_name = "".join(x for x in name if x.isalnum() or x in " _-").rstrip()
                output_filename = f'output/letter_for_{safe_name}.txt'

                with open(output_filename, 'w') as output_file:
                    output_file.write(personalized_letter)
                print(f"Created letter for {name}")

    except FileNotFoundError:
        print("Error: contacts.csv not found in the data directory.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    create_mail_merge()
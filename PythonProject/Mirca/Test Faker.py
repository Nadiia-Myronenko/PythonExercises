from faker import Faker
test = Faker()
print('Name:',test.name())
print('Geburtsdatum:', test.date_of_birth())
print(f'Adresse: \n {test.address()}')
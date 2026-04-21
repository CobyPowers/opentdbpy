from opentdbpy import Client

client = Client()

question = client.get_questions(amount=1, type='boolean')

print(question[0].__dict__)

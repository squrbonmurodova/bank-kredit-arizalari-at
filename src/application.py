
applications = []

def add_application(name, amount, term):
    application = {
        "id": len(applications) + 1,
        "name": name,
        "amount": amount,
        "term": term,
        "status": "Yangi"
    }

    applications.append(application)
    return application

print(add_application("Ali Valiyev", 50000000, 24))

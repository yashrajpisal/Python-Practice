

def subscriptionApp(subAppRef):
    def quizAttempt():
        print("Attempting quiz for subscription")
        subAppRef()
        print("Win competition and get Netflix subscription")
    return quizAttempt

@subscriptionApp
def subscription():
    print("Netflix")
subscription()

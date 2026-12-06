
print("Start code")
class BiryaniSamplyException(Exception):
    pass

class Order():
    biryaniCount = 1
    def __init__(self):
        print("Order Constructor")
    def getBiryani(self):
        if self.biryaniCount == 0:
            raise BiryaniSamplyException("Ghari ja...")
        else:
            print("Serving..")
            self.biryaniCount -=1

obj = Order()
obj.getBiryani()
obj.getBiryani()
print("End Code")

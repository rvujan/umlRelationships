class Printer:
    def print_document(self):
        print("Document printing...")

class Computer:
    def start(self):
        Printer().print_document()

Computer().start()

#The computer temporarily uses the printer to print a document. The computer depends on the printer for that specific task.

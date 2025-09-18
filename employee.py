class employee():
    def __init__(self, name, id=None,department=None):
        self.name=name
        self.id=id
        self.department=department

    def display(self):
            print(f"Name:{self.name}")
            if self.id:
                 print(f"ID:{self.id}")
            if self.department:    
                print(f"Department:{self.department}")

employee1=employee("Arpit")        
employee1.display()

employee2=employee("Shilpa","101")
employee2.display()
        

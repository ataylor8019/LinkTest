class Link():
    def __init__(self):
        self.__Previous=None
        self.__Next=None
        self.__Value=None
        self.__ID=None
    def Next(self):
        return self.__Next
        
    def Previous(self)
        return self.__Previous
        
    def NextSet(self, link_):
        self.__Next = link_
        
    def PreviousSet(self, link_):
        self.__Previous = link_
    
    def ValueSet(self,value_=None):
        self.__Value = value_
        
    def IDSet(self, ID_ = None):
        if self.__Previous:
            self.__ID = str(int(self.__Previous.ID()) + 1).zfill(5)
        else:
            self.__ID = str(ID_).zfill(5)
            
    def Value(self):
        return self.__Value
        
    def ID(self):
        return self.__ID        
        
        
        
testLink = Link()
testLink.IDSet(1)
testNextLink = Link()
testLink.NextSet(testNextLink)
testNextLink.PreviusSet(testLink)
testNextLink.IDSet()

print(testLink.ID())
print(testNextLink.ID())
print(testLink.Next().ID())
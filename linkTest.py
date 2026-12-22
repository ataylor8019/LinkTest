class Link():
    def __init__(self, previous_=None, next_ = None):
        self.__Previous=previous_
        self.__Next=next_
        self.__Value=None
        self.__ID=None
        
    def Next(self):
        return self.__Next
        
    def Previous(self):
        return self.__Previous
        
    def NextSet(self, link_):
        self.__Next = link_
        
    def PreviousSet(self, link_):
        self.__Previous = link_
    
    def BiLinkNextSet(self, link_):
        self.__Next = link_
        self.__Next.PreviousSet(self)
        
    def BiLinkPreviousSet(self, link_):
        self.__Previous = link_
        self.__Previous.NextSet(self)
        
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
        
        
        
        
testLink_1 = Link()
testLink_1.IDSet(1)
testLink_2 = Link()

testLink_1.BiLinkNextSet(testLink_2)
testLink_2.IDSet()




# Check to see if bi directional link works. testLink_1 should be previous to testLink_2 even though we did not use the public PreviousSet method directly.
print(testLink_1.ID())
print(testLink_1.Next().ID())

print(testLink_2.ID())
print(testLink_2.Previous().ID())
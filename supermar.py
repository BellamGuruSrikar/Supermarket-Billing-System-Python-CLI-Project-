from datetime import datetime

name=input('Enter your name: ')
#list of items
lists='''

Fruits & Vegetables                Dairy & Beverages                  Sugar & Salt
    *1.Potatoes - ₹35/kg              *6.Milk      - ₹60/liter           *11.Trust Sunehra Mineral Sugar - ₹75/kg 
    *2.Onions   - ₹50/kg              *7.Yogurt    - ₹150/kg             *12.Tata Table Salt - ₹25/kg 
    *3.Tomatoes - ₹52/kg              *8.Cheese    - ₹200/kg             *13.Tata Rock Salt - ₹25/kg 
    *4.Bananas  - ₹65/dozen           *9.Amul Ghee - ₹582/kg
    *5.Apples   - ₹200/kg             *10.paneer   - ₹110/kg

Grains & Staples                                       Other Essentials
    *13.India Gate Basmati Rice Dubar  - ₹135/kg            *18.Cooking Oil - ₹250/liter
    *14.aawat Rozana Gold Basmati Rice - ₹95/kg             *19.Coffee      - ₹300/kg
    *15.Good Life Boiled Kolam Rice    - ₹61/kg             *20.Tea         - ₹280/kg
    *16.Aashirvaad Whole Wheat Atta    - ₹55/kg             *21.colgate     - ₹85/each
    *17.Aashirvaad Multigrain Atta     - ₹65/kg             *22.Boost       - ₹90/each
    
'''
price=0
pricelist=[]
totalprice=0
finalfinalprice=0
ilist=[]
qlist=[]
plist=[]

#lists number of items
items={1 :35,  2 :50,  3 :52,
       4 :65,  5 :200, 6 :60,
       7 :150, 8 :200, 9 :582,
       10:110, 11:75, 12:25,
       13:135,  14:95,  15:61,
       16:55,  17:65,  18:250,
       19:300, 20:280, 21:85,  22:90
       }

#name of items according to the lists number
list_num={
    1 :'Potatoes',   7:'Yogurt',                        13:'India Gate Basmati Rice Dubar',    19:'Coffee',
    2 :'Onions',     8:'Cheese',                        14:'aawat Rozana Gold Basmati Rice',   20:'Tea',
    3 :'Tomatoes',   9:'Amul Ghee',                     15:'Good Life Boiled Kolam Rice',      21:'colgate', 
    4 :'Bananas',    10:'paneer',                       16:'Aashirvaad Whole Wheat Atta',      22:'Boost',        
    5 :'Apples',     11:'Trust Sunehra Mineral Sugar',  17:'Aashirvaad Multigrain Atta' ,                                              
    6 :'Milk',       12:'Tata Table Salt',              18:'Cooking Oil',                               
                                                                   
                                                                    
}

print(lists)

for i in range(len(items)):
    inp1=int(input("if you want to buy items press 1 or 2 for exit:"))
    if inp1==2:
        break
    if inp1==1:
        item=int(input("Enter your items number from the list: "))
        quantity=int(input("Enter quantity: "))
        if item in items.keys():
            price=quantity*(items[item])
            pricelist.append((item,quantity,items,price))
            totalprice+=price
            ilist.append(item)
            qlist.append(quantity)
            plist.append(price)
            gst=(totalprice*5)/100
            finalamount=gst+totalprice
        else:
            print("sorry you entered item is not available")
    else:               
        print("you entered wrong number")
    inp=input("can i bill the items yes(1) or no(0): ")
    if inp=="1":
        pass
        if finalamount!=0:
            print(29*'=',"Thursday's Mart",29*"=")
            print(32*" ","chittoor")
            print("Name:",name,(35-len(name))*" ","Date:",datetime.now())
            print(75*"-")
            print("sno",15*' ',"items",15*' ',"quantity",14*' ',"price")
            print(75*"-")
            for i in range(len(pricelist)):
                print(i+1,(18-len(str(i)))*' ',list_num[ilist[i]],(23-len(list_num[ilist[i]]))*' ',qlist[i],(15-len(str(qlist[i])))*' ',(8-len(str(float(plist[i]))))*' ',float(plist[i]))
            print(75*"-")
            print(50*' ',"Totalamount:","Rs",float(totalprice))
            print("GST amount",52*" ","Rs ",gst)
            print(75*"-")
            print(50*' ',"Finalamount:","Rs",finalamount)
            print(75*"-")
            print(25*' ',"Thanks for visiting!")
            print(75*" ")
            break
        else:
            print("you have not Buy any item!")


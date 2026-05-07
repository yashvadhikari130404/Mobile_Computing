import numpy as np ;

c1 = [1,1,1,1] ;
c2 = [1,-1,1,-1] ;
c3 = [1,1,-1,-1] ;
c4 = [1,-1,-1,1] ;

rc =[] ;

print("Enter data bits ") ;
d1 = int(input("D1 = ")) ;
d2 = int(input("D2 = ")) ;
d3 = int(input("D3 = ")) ;
d4 = int(input("D4 = ")) ;

r1 = np.multiply(c1,d1) ;
r2 = np.multiply(c2,d2) ;
r3 = np.multiply(c3,d3) ;
r4 = np.multiply(c4,d4) ;

resultant_channel = r1+r2+r3+r4 ;
print("Resultant channel is ",resultant_channel) ;

channel = int(input("Enter station to listen for c1 =1 , c2 = 2 , c3 = 3 , c4 = 4 ")) ;
if channel == 1 :
    rc = c1 ;
elif channel == 2 :
    rc = c2 ;
elif channel == 3 :
    rc = c3 ;
elif channel == 4 :
    rc = c4 ;

inner_product = np.multiply(resultant_channel,rc) ;
print("Inner product is ",inner_product) ;
res1 = sum(inner_product) ;
data = res1/len(inner_product);
print("Data is ",data) ;
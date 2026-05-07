c1 = [1,1,1,1] ;
c2 = [1,-1,1,-1] ;
c3 = [1,1,-1,-1] ;
c4 = [1,-1,-1,1] ;

rc =[] ;

disp("Enter data bits ") ;
d1 = input("D1 = ") ;
d2 = input("D2 = ") ;
d3 = input("D3 = ") ;
d4 = input("D4 = ") ;

r1 = c1 .* d1 ;
r2 = c2 .* d2 ;
r3 = c3 .* d3 ;
r4 = c4 .* d4 ;

resultant_channel = r1+r2+r3+r4 ;
disp("Resultant channel is ") ;
disp(resultant_channel) ;

channel = input("Enter station to listen for c1 =1 , c2 = 2 , c3 = 3 , c4 = 4 ") ;

if channel == 1
    rc = c1 ;
elseif channel == 2
    rc = c2 ;
elseif channel == 3
    rc = c3 ;
elseif channel == 4
    rc = c4 ;
end

inner_product = resultant_channel .* rc ;
disp("Inner product is ") ;
disp(inner_product) ;

res1 = sum(inner_product) ;
data = res1/length(inner_product);

disp("Data is ") ;
disp(data) ;
def function_name_print(normal , *args , **kwargs):
    print(normal)
    for i in args:
        print(i)

    for key , value in kwargs.items():
        print(f"{key} : {value}")
            
har = [1, 2, 3, 4, 5]
normal = "This is normal argument"
kw = {"name" : "harsh" , "age" : 20}
function_name_print(normal , *har , **kw)
def calculator():
    print("=== الحاسبة الذكية ===")  
    while True:
        print("\nالعمليات : +  -  *  /")
        print("اكتب 'quit' للخروج")
        a = input("الرقم الاول: ")
        if a == 'quit':
            break            
        op = input("العملية: ")
        b = input("الرقم الثاني: ")        
        try:
            a = float(a)
            b = float(b)            
            if op == '+':
                result = a + b
            elif op == '-':
                result = a - b
            elif op == '*':
                result = a * b
            elif op == '/':
                if b == 0:
                    print("يا غبي لا تستخدم الصفر!")
                    continue
                result = a / b
            else:
                print("عملية غلط!")
                continue                
            print(f"الجواب: {result}")            
        except ValueError:
            print("خطأ!! استخدم ارقام!")
calculator()
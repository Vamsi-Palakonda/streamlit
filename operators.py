from streamlit import text_input, selectbox, button,success,title,write,error,streamlit as st
title("Simple Calculator App")
write("This app performs basic arithmetic operations between two numbers.")

a=text_input("enter a number : ")
b=text_input("enter another number : ")
c=selectbox("select operation",["select operation","Addition","Subtraction","Multiplication","Division"])
if button("Submit"):
    if not a or not b:
        error("Please enter both numbers")

    else:
        try:
            a=float(a)
            b=float(b)
        
            if c=="Addition":
                result=a+b
            
            elif c=="Subtraction":
                result=a-b
                
            elif c=="Multiplication":
                result=a*b
                
            elif c=="Division":
                try:
                    result=a/b
                    
                except ZeroDivisionError:
                    error("Error: Division by zero is not allowed")
                    result=None
            else:
                error("Please select an operation")
            if result is not None:
                success(f"The result of {c} is: {result}")
        except ValueError:
            error("Invalid input. Please enter numeric values.")
        except Exception as e:
            error(f"An error occurred: {e}")


        
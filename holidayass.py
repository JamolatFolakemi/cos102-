status = int(input("Enter filing status (0 - single, 1 - married jointly, 2 - married separately, 3 - head of household): "))
income = float(input("Enter taxable income: "))

# Single filing
if status == 0:
    if income <= 8350: # first bracket
        tax = income* 0.10
    elif income <= 33950: # second bracket
        tax = ((income - 8350) *0.15) +  (8350* 0.10) 
    elif income <= 82250: # third bracket
        tax = ((income - 33950) * 0.25) + ((33950 - 8350) * 0.15)
    elif income <= 171550: # fourth bracket
        tax = ((income - 82250) * 0.28) + ((82250 - 33950) * 0.25) + ((33950 - 8350) * 0.15) +( 8350 *0.10)   
    elif income <= 37950: # fifth bracket
        tax = ((income - 171550 )* 0.33) +((171550- 82250) * 0.28 )+ ((82250 - 33950) * 0.25) + ((33950 - 8350) * 0.15) +( 8350 *0.10)     
    else: # last bracket
        tax =((income - 372950) * 0.35) +((372950 - 171550 )* 0.33) +((171550- 82250) * 0.28 )+ ((82250 - 33950) * 0.25) + ((33950 - 8350) * 0.15) +( 8350 *0.10)     

# married jointly               
if status == 1:
    if income <= 16700: # first bracket
        tax = income * 0.10
    elif income <= 67900: # second bracket
        tax = ((income - 16700) *0.15) + (16700* 0.10) 
    elif income <= 137050: # third bracket
        tax =((income - 67900) * 0.25 ) +  ((69700 - 16700) * 0.15) + (16700* 0.10)
    elif income <= 208850: # fourth bracket
        tax = ((income - 137050) * 0.28) + ((137050- 67900) * 0.25 ) +  ((69700 - 16700) * 0.15) + (16700* 0.10)  
    elif income <= 372950: # fifth bracket
        tax =((income - 208850) * 0.33) + ((208850 - 137050) * 0.28) + ((137050- 67900) * 0.25 ) +  ((69700 - 16700) * 0.15) + (16700* 0.10)
    else:  # last bracket
        tax = ((income - 372950 ) * 0.35) + ((372950 - 208850) * 0.33) + ((208850 - 137050) * 0.28) + ((137050- 67900) * 0.25 ) +  ((69700 - 16700) *0.15) + (16700* 0.10)    
# married seperately
if status == 2:
    if income <= 8350: # first bracket
        tax = income * 0.10
    elif income <= 33950: # second bracket            
        tax =((income - 8350) *0.15) + (8350* 0.10)
    elif income <= 68525: # third bracket
        tax =((income - 33950) * 0.25) + ((33950 - 8350) *0.15) + (8350* 0.10)
    elif income <= 104425: # fourth bracket
        tax =((income - 68525) * 0.28) + ((68525- 33950) * 0.25) + ((33950 - 8350) *0.15) + (8350* 0.10)
    elif income <= 186475: # fifth bracket
        tax = ((income - 104425) * 0.33) + ((104425 - 68525) * 0.28) + ((68525- 33950) * 0.25) + ((33950 - 8350) *0.15) + (8350* 0.10)
    else:  # last bracket
        tax = ((income - 186475) * 0.35) + ((186475 - 104425) * 0.33) + ((104425 - 68525) * 0.28) + ((68525- 33950) * 0.25) + ((33950 - 8350) *0.15) + (8350* 0.10)
 # head of household       
if status == 3:
    if income <= 11950: # first bracket
        tax = income * 0.10
    elif income <=45500: # second bracket
        tax = ((income - 11950 )*0.15) + (11950 * 0.10)
    elif income <= 117450: # third bracket
        tax = ((income - 45500) * 0.25 )+ ((45500 - 11950 )*0.15) + (11950 * 0.10)    
    elif income <= 190200: # forth bracket
        tax = ((income - 117450 )* 0.28 )+ ((117450 - 45500) * 0.25 )+ ((45500 - 11950 )*0.15) + (11950 * 0.10)     
    elif income <= 372950: # fifth bracket
        tax =((income - 190200) * 0.33) +  ((190200 - 117450 )* 0.28 )+ ((117450 - 45500) * 0.25 )+ ((45500 - 11950 )*0.15) + (11950 * 0.10)    
    else:  # last bracket
        tax = ((income - 372950) * 0.35 ) + ((372950 - 190200) * 0.33) +  ((190200 - 117450 )* 0.28 )+ ((117450 - 45500) * 0.25 )+ ((45500 - 11950 )*0.15) + (11950 * 0.10)  

if status < 0 or status > 3:
    print("Error: invalid status")
else: 
    print(f" your tax is {tax}")
#thank you sir!!!!
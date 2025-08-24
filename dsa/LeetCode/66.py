def plusOne(digits):
        ln = len(digits)

        if digits[ln-1] != 9:
            digits[ln-1]+=1
            return digits
        
        
        count = 0
        for i in digits:
            if i == 9:
                count +=1

        if count == ln:
            for i in range(ln-1,-1,-1):
                if digits[i] == 9:
                    digits[i] = 0

            digits[i] = 1
            digits.append(0)

            return digits

        
        for i in range(ln-1,-1,-1):
            if digits[i] ==9:
                digits[i] = 0
            else:
                break

        digits[i] +=1
        return digits
    
    
    

print(plusOne([9,9,9]))
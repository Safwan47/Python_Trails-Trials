key=map(str, input("Enter Key in format of xxx-xxx-xxx").split('-'))
print(str(key))


















'''dupecheck=[]
numcheck=[]
ncheck=[]

def is_valid_master_key():
    #first segment valid or not
    if ord(key[0])<ord(key[1])<ord(key[2]) and ord(key[0])>=65 and ord(key[2])<=90:
        #starting of second segment
        if key[3]=='-':
            i=4
            while key[i]!='-':
                if key[i] not in numcheck:
                    key[i].append(numcheck)
                    i+=1
                else:
                    return False
                ncheck=numcheck.copy()
                numcheck.sort()

                if numcheck == ncheck:
                    #starting of third segment
                    

                else:
                    return False
      

        else:
            return False

    else:
        return False
'''
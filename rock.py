import random
rock='''
    ---------
---'           )
          ----    
          (-----)
          (-----)
---       (----)
        --(---)
   ''' 
paper='''
    -------
---'       )
       ---------------
                      )
          ------------
                 )
          -------
               )
---       ------  
             )               
    ---------  
    '''
scissors=   '''
    ---------
---'         ) 
         -----------
                    )
            --------
                     )
          -----------
---'      (-----)
     -- (----) 
     '''
images=[rock,paper,scissors]     
user=int(input("enter your choice 0 for rock,1 for paper, 2 for sissor"))
if user>=3 or user<0:
    print("invalid number")
else:
    print(images[user])
    computer=random.randint(0,2)
    print("computer choice:")
    print(images[computer])
    if computer == user:
        print("its a draw")
    elif computer > user:
        print("you are loss")     
    elif user > computer:
        print("you are win")
    elif computer == 0 and user == 2:
        print("you loss")
    elif user == 0 and computer == 2:
        print("you win")
    
     
                 
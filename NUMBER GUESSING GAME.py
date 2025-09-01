import random
#v=int(input('Enter you changes '))
changes=5

a=random.randint(1,20)
z=0
i=0
while(z<5):
	print(f'your changes = {changes} ! only')
	n=int(input('Guess no between 1 to 20 '))
	i=i+1
	z=z+1
	changes-=1
	if(n==a):
		print('')
		print(f'You win the answer is {a} ')
		print('')
		print(f'you complete it in  {i} tries\nthanks for playing')
		break
	
	elif(n>a):
		print('big ')
	else:
		print('small')


if(n!=a):
 print(f'nice try but you lose the answer is {a} 🖕🖕🖕')
 #print(f'Your {v} changes are dead !\n\t🖕🖕🖕🖕🖕🖕\n')
		
		

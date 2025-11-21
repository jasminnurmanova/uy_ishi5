#1
# with open("input.txt", "r") as f:
#     data = f.read().split()
#
# numbers = []
# for x in data:
#     numbers.append(int(x))
#
# positive = []
# negative = []
#
# for n in numbers:
#     if n > 0:
#         positive.append(n)
#     elif n < 0:
#         negative.append(n)
#
# positive.reverse()
# negative.reverse()
#
# with open("musbat.txt", "w") as f:
#     for num in positive:
#         f.write(str(num) + "\n")
#
# with open("manfiy.txt", "w") as f:
#     for num in negative:
#         f.write(str(num) + "\n")

#2
# with open("input.txt", "r") as f:
#     data = f.read().split()
# numbers = []
# for x in data:
#     numbers.append(float(x))
# summ = 0
# count = 0
# for n in numbers:
#     summ += n
#     count += 1
# if count > 0:
#     orta = summ / count
# else:
#     orta = 0
#
# print(orta)


#3
# with open("input.txt", "r") as f:
#     data = f.read().split()
#
# numbers = []
# for x in data:
#     numbers.append(float(x))
# summ = 0
#
# for i in range(len(numbers)):
#     if (i + 1) % 2 == 0:
#         summ += numbers[i]
#
# print(summ)

#6
# with open("input.txt", "r") as f:
#     numbers = [float(x) for x in f.read().split()]
# found = False
# for i in range(1, len(numbers) - 1):
#     if numbers[i] < numbers[i-1] and numbers[i] < numbers[i+1]:
#         print(numbers[i])
#         found = True
#         break
#
# if not found:
#     print("Lokal minimum topilmadi")


#7
# with open('input.txt','r') as f:
#     number=[float[i] for i in f.read.split()]
# found=False
#
# for i in range (1,len(number)-1):
#     if number[i]>number[i-1] and number[i] >number[i+1]:
#         print(number[i])
#         found=True
#         break
#
# if not found:
#     print("Lokal maximum yoq")


#8
# with open('input.txt','r') as f:
#     number=[float[i] for i in f.read().split()]
#
# count=0
# for i in range(1,len(number)-1):
#     if number[i]>number[i-1] and number[i] >number[i+1] or \
#      number[i] < number[i - 1] and number[i] < number[i + 1]:
#         count+=1
# print(count)


#9
# with open('input.txt','r') as f:
#     number=[float[i] for i in f.read.split()]
# found=[]
#
# for i in range (1,len(number)-1):
#     if number[i]>number[i-1] and number[i] >number[i+1]:
#         found.append(number[i])
#
# found.sort()
# with open('newfile.txt', 'w') as f:
#     for val in found:
#         f.write(str(val) + '\n')

#10
# with open('input.txt','r') as f:
#     number=[float[i] for i in f.read().split()]
#
# count=[]
# for i in range(1,len(number)-1):
#     if number[i]>number[i-1] and number[i] >number[i+1] or \
#      number[i] < number[i - 1] and number[i] < number[i + 1]:
#         count.append(number[i])
# count.sort()
# count.reverse()
# with open('newfile.txt', 'w') as f:
#     for val in count:
#         f.write(str(val) + '\n')


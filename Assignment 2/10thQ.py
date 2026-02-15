#Q10: Given a nested list. Write a python program to extend it with adding sub list [&quot;h&quot;, &quot;i&quot;, &quot;j&quot;]
#in a such a way that it will look like the following list
#Given List:
#list1 = [&quot;a&quot;, &quot;b&quot;, [&quot;c&quot;, [&quot;d&quot;, &quot;e&quot;, [&quot;f&quot;, &quot;g&quot;], &quot;k&quot;], &quot;l&quot;], &quot;m&quot;, &quot;n&quot;]
#Sub List to be added = [&quot;h&quot;, &quot;i&quot;, &quot;j&quot;]

list1 =["a" , "b" , ["c" ,["d" , "e", ["f" , "g"] ,"k"] , "l"] , "m" , "n"]

sub=["h" , "i" , "j"]

list1[2][1][2].append(sub)

print(list1)

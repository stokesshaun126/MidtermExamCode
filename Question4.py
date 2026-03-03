# list (mutable)
nums = [10, 20, 30]
print(nums)

nums[1] = 999          # you can change something in the list while it stays in place
print(nums)


# string (immutable)
word = "hello"
print(word)

# word[0] = "H"        # python will say theres an error as you can't change a letter in "hello" while it stays in place

word = "H" + word[1:]  # the only way to adjust the previous string is to add to it like we see here
print(word)
def isPalindrome( x):
        """
        :type x: int
        :rtype: bool
        """
        ori =x
        rev=0
        while x>0:
            dig= x % 10
            rev = rev * 10 + dig
            x =x // 10

        if ori == rev:
            return True
        else:
            return False

x =int(input ("Enter a Number : "))
print(isPalindrome(x))
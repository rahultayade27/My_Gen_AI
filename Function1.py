def profile(name : str, age : int, email : str)-> str:
    isAdult = False

    if age >18:
        isAdult = True

        return "Name of candidate:" + name +  " email " + email +  " is candidate adult:" + str(isAdult)

    print(profile("Rahul",30,"rahultayade344@gmail.com"))



        
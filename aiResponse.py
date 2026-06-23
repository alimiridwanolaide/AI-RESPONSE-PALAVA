def AI_RESPONSE():
    import webbrowser
    dictResponse = {
        "HACKING":"HACKING IS THE WAY OF GETTING INTO A SYSTEM WITHOUT THE CONSENT OF THE OWNNER",
        "CYBER SECURITY":"THIS IS THE CONTINOUS PRACTICING OF PROTECTING SYSTEMS AND DATA FROM CYBER ATTACK",
        "PROGRAMMING":"THIS IS THE WAY OF COMMUNICATING WITH THE COMPUTER WITH A SPECIFIC ARTIFICIAL TO CARRY OUT A SPECIFIC TASK",
        "PROGRAMMING LANGUAGE":"THIS IS THE  ARTIFICIAL LANGUAGE USED IN COMMUNICATING WITH THE COMPUTER, EXAMPLE INCLUDE PYTHON,JAVA,JAVASCRIPT,C,C++,C#,PHP,GOLANG"
    }
    print("YOU ARE WELCOME TO THE ULTIMATE CYBER AI")
    user_input = input("input your search")
    if user_input.upper() in dictResponse.keys():
        print(dictResponse[user_input.upper()])
    else:
        searchReq = input("This query was not found, Do you want to search on web brower? Y/N ")
        if searchReq == "Y":
            webbrowser.open(f"https://www.google.com/search?q={user_input}")
        else:
            print("input was not found, please try again later")
AI_RESPONSE()
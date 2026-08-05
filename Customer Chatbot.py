print('Hello, I am Nova!')
name = input('What do i call you? ')
print('Hii,', name, 'Nice to meet you!', '\nPlease answer the following questions')
h = input('Was your order placed within the last week? ')

if h == 'yes' or h == 'Yes':
    oid = input('Please enter the product id ')
    print('What can i help you with?\n1.Feedback\n2.Return\n3.Replace\n4.Other')
    select = input()
    print('You selected', select)

    if select == 'Feedback' or select == 'feedback':
        input('Please enter your feedback')
        print('Thank you for the feedback, it helps us in improving our services')

    elif select == 'Return' or select == 'return':
        reason = input('Why do you want to return this product?\n1.Size issue\n2.Quality issue\n3.Damaged item\n4.Other\n')
        freturn = input('Please elaborate your reason for return ')
        print('I have sent your return request for further enquiry, please check your orders page in the app')
        mhelp = input('Do you need more help? ')
        if mhelp == 'No' or mhelp == 'no':
            print('It was great to help you')
        else:
            print('Please start from the start')

    elif select == 'Replace' or select == 'replace':
        reason = input('Why do you want to replace this product?\n1.Size issue\n2.Damaged item\n3.Other\n')
        freturn = input('Please elaborate your reason for replace ')
        print('I have sent your replace request for further enquiry, please check your orders page in the app')
        mhelp = input('Do you need more help? ')
        if mhelp == 'No' or mhelp == 'no':
            print('It was great to help you')
        else:
            print('Please start from the start')

    elif select == 'Other' or select == 'other':
        query = input('How can I help you?\n1.Size issue\n2.Damaged item\n3.Other\n')
        print('Please contact us on +91 1234567890')
        mhelp = input('Do you need more help? ')
        if mhelp == 'No' or mhelp == 'no':
            print('It was great to help you')
        else:
            print('Please start from the start')
    else:
        print("Sorry..I didnot get you")
elif h == 'no' or h == 'No':
    print('For assistance on orders older than last week, kindly contact us on +91 1234567890')

else:
    print('Sorry...I did not get you')

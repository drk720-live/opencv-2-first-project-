import cv2 # import library

print("gray")

path = input("input image path: ") # input image path from user
image = cv2.imread(path)

if image is not None:
    print("select your task: \nA: show input image \nB: convert to gray scale \nC: save image in gray scale")
    option = input("enter your answer: ")

    if option.upper() == "A":
        cv2.imshow("input image", image) # display image
        cv2.waitKey(0)
    
    elif option.upper() == "B":
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY) # convert to grayscale
        cv2.imshow("grayscale image", gray) # display image
        cv2.waitKey(0)

    elif option.upper() == "C":
        print("grayscale image successfully save in 'Output' folder as 'Lenna_grayscale.png'")
        cv2.imwrite("Output/Lenna_grayscale.png", gray) # save image

else:
    print("image not found")
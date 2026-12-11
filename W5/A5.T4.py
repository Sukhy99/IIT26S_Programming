def askDimension(PPrompt: str) -> int:
   Feed = float(input("Insert {PPrompt}: "))
   return Feed

def calcRectangleArea(PWidth:float, PHeight:float) -> float:
    Area  = PWidth * PHeight
    return Area

def main():
    print("Program staring")
    Width = askDimension("width")
    Height = askDimension("height")
    Area = calcRectangleArea(Width, Height)
    print()
    print(f"Area of rectangle: {Area}²")
    print("Programe ending.")
    return None
main()
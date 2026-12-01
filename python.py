import sys

def total_amount(shoes, clothes, mobile, watch):
    return shoes + clothes + mobile + watch

if __name__ == "__main__":
    shoes = float(input(sys.argv[1]))
    clothes = float(input(sys.argv[2]))
    mobile = float(input(sys.argv[3]))
    watch = float(input(sys.argv[4]))

    print("Total Amount:",
          total_amount(shoes, clothes, mobile, watch))
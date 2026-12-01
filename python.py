import sys

def total_amount(shoes, clothes, mobile, watch, speaker):
    return shoes + clothes + mobile + watch + speaker

if __name__ == "__main__":
    shoes = float(sys.argv[1])
    clothes = float(sys.argv[2])
    mobile = float(sys.argv[3])
    watch = float(sys.argv[4])
    speaker = float(sys.argv[5])

    print("Total Amount:",
          total_amount(shoes, clothes, mobile, watch, speaker))
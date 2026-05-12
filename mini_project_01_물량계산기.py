'''
def calc_beam(length, count):
    """보 물량 계산 (길이 × 개수)"""
    return length * count

def calc_column(height, count):
    """기둥 물량 계산 (높이 × 개수)"""
    return height * count

def calc_slab(width, height):
    """슬래브 물량 계산 (면적)"""
    return width * height

# 테스트
print(f"보 총 길이: {calc_beam(6, 10)}m")
print(f"기둥 총 높이: {calc_column(3.5, 8)}m")
print(f"슬래브 면적: {calc_slab(10, 15)}㎡")
'''

'''
def calc_beam(length, count):
    return length * count

def calc_column(height, count):
    return height * count

def calc_slab(width, height):
    return width * height

def main():
    print("=== 부재 물량 계산기 ===")
    print("1. 보")
    print("2. 기둥")
    print("3. 슬래브")
    
    choice = input("부재 선택 (1/2/3): ")
    
    if choice == "1":
        length = float(input("보 길이(m): "))
        count = int(input("개수: "))
        print(f"보 총 길이: {calc_beam(length, count)}m")
    
    elif choice == "2":
        height = float(input("기둥 높이(m): "))
        count = int(input("개수: "))
        print(f"기둥 총 높이: {calc_column(height, count)}m")
    
    elif choice == "3":
        width = float(input("슬래브 가로(m): "))
        height = float(input("슬래브 세로(m): "))
        print(f"슬래브 면적: {calc_slab(width, height)}㎡")
    
    else:
        print("잘못된 입력입니다.")

main()
'''

'''
def calc_beam(length, count):
    return length * count

def calc_column(height, count):
    return height * count

def calc_slab(width, height):
    return width * height

def main():
    results = []
    
    while True:
        print("\n=== 부재 물량 계산기 ===")
        print("1. 보")
        print("2. 기둥")
        print("3. 슬래브")
        print("4. 종료 및 결과 출력")
        
        choice = input("부재 선택 (1/2/3/4): ")
        
        if choice == "1":
            length = float(input("보 길이(m): "))
            count = int(input("개수: "))
            total = calc_beam(length, count)
            results.append(f"보 {count}개 → 총 길이 {total}m")
        
        elif choice == "2":
            height = float(input("기둥 높이(m): "))
            count = int(input("개수: "))
            total = calc_column(height, count)
            results.append(f"기둥 {count}개 → 총 높이 {total}m")
        
        elif choice == "3":
            width = float(input("슬래브 가로(m): "))
            height = float(input("슬래브 세로(m): "))
            total = calc_slab(width, height)
            results.append(f"슬래브 → 면적 {total}㎡")
        
        elif choice == "4":
            print("\n=== 최종 물량 결과 ===")
            for i, r in enumerate(results, 1):
                print(f"{i}. {r}")
            break
        
        else:
            print("잘못된 입력입니다.")

main()
'''

def calc_beam(length, count):
    return length * count

def calc_column(height, count):
    return height * count

def calc_slab(width, height):
    return width * height

def main():
    results = []
    
    while True:
        print("\n=== 부재 물량 계산기 ===")
        print("1. 보")
        print("2. 기둥")
        print("3. 슬래브")
        print("4. 종료 및 결과 출력")
        
        choice = input("부재 선택 (1/2/3/4): ")
        
        if choice == "1":
            length = float(input("보 길이(m): "))
            count = int(input("개수: "))
            total = calc_beam(length, count)
            results.append(f"보 {count}개 → 총 길이 {total}m")
        
        elif choice == "2":
            height = float(input("기둥 높이(m): "))
            count = int(input("개수: "))
            total = calc_column(height, count)
            results.append(f"기둥 {count}개 → 총 높이 {total}m")
        
        elif choice == "3":
            width = float(input("슬래브 가로(m): "))
            height = float(input("슬래브 세로(m): "))
            total = calc_slab(width, height)
            results.append(f"슬래브 → 면적 {total}㎡")
        
        elif choice == "4":
            print("\n=== 최종 물량 결과 ===")
            for i, r in enumerate(results, 1):
                print(f"{i}. {r}")
            break
        
        else:
            print("잘못된 입력입니다.")

main()


import ezdxf

width = 500
height = 500

doc = ezdxf.new()
msp = doc.modelspace()

msp.add_lwpolyline(
    [(0, 0), (width, 0), (width, height), (0, height)],
    close=True
)

msp.add_line((width/2, 0), (width/2, height))
msp.add_line((0, height/2), (width, height/2))

msp.add_text(
    f"C1 - {width}x{height}",
    dxfattribs={"height": 30, "insert": (width/2, -60)}
)

doc.saveas("column_section.dxf")
print("column_section.dxf 저장 완료")

import os
import ezdxf


# =========================
# 부재 정보 저장 리스트
# =========================
member_list = []


# =========================
# 부재 그리기 함수
# =========================
def draw_member(msp, member_type, width, height, x_offset):

    # 외곽선
    msp.add_lwpolyline(
        [
            (x_offset, 0),
            (x_offset + width, 0),
            (x_offset + width, height),
            (x_offset, height)
        ],
        close=True
    )

    # 기둥 중심선
    if member_type == "COLUMN":

        msp.add_line(
            (x_offset + width / 2, 0),
            (x_offset + width / 2, height)
        )

        msp.add_line(
            (x_offset, height / 2),
            (x_offset + width, height / 2)
        )

    # 문자
    msp.add_text(
        f"{member_type} {width:.0f}x{height:.0f}",
        dxfattribs={"height": 30}
    ).set_placement((x_offset + width / 2, -60))

    return x_offset + width + 500


# =========================
# 물량 저장 함수
# =========================
def save_member_data(member_type, width, height, length, count):

    # mm → m 변환
    width_m = width / 1000
    height_m = height / 1000

    # 부피 계산
    volume = width_m * height_m * length * count

    # 데이터 저장
    member_data = {
        "type": member_type,
        "width": width,
        "height": height,
        "length": length,
        "volume": volume,
        "count": count

    }

    member_list.append(member_data)


# =========================
# 물량표 TXT 저장
# =========================
def save_quantity_report(path, filename):

    txt_name = filename.replace(".dxf", "_물량표.txt")

    txt_path = os.path.join(path, txt_name)

    total_volume = 0

    with open(txt_path, "w", encoding="utf-8") as f:

        f.write("===== 부재 물량표 =====\n\n")

        for i, member in enumerate(member_list, start=1):

            f.write(f"[{i}]\n")
            f.write(f"종류 : {member['type']}\n")

            f.write(
                f"크기 : "
                f"{member['width']:.0f} x "
                f"{member['height']:.0f} mm\n"
            )

            f.write(f"길이 : {member['length']:.2f} m\n")

            f.write(
                f"부피 : "
                f"{member['volume']:.3f} ㎥\n"
            )

            f.write(
                f"개수 : "
                f"{int(member['count'])} 개\n\n"
            )

            total_volume += member['volume']

        f.write("========================\n")
        f.write(f"총 부피 : {total_volume:.3f} ㎥\n")

    print(f"\n물량표 저장 완료: {txt_path}")


# =========================
# 메인 함수
# =========================
def main():

    # 저장 경로
    path = "/Users/hwang-gyuseon/Desktop"

    # 파일 이름
    filename = input("파일 이름 입력: ") + ".dxf"

    full_path = os.path.join(path, filename)

    # 새 도면 생성
    doc = ezdxf.new()

    # 단위 설정(mm)
    doc.units = ezdxf.units.MM

    msp = doc.modelspace()

    # 도면 배치 위치
    x_offset = 0

    # =========================
    # 반복 시작
    # =========================
    while True:

        print("\n=== 자동 단면 그리기 ===")
        print("1. 보")
        print("2. 기둥")
        print("3. 슬래브")
        print("4. 저장 후 종료")

        choice = input("부재 선택 (1/2/3/4): ")

        # =========================
        # 보
        # =========================
        if choice == "1":

            width = float(input("보 너비(m): ")) * 1000
            height = float(input("보 높이(m): ")) * 1000
            length = float(input("보 길이(m): "))
            count = int(input("보 개수: "))

            x_offset = draw_member(
                msp,
                "BEAM",
                width,
                height,
                x_offset
            )

            save_member_data(
                "BEAM",
                width,
                height,
                length,
                count
            )

            print("보 단면 추가 완료")

        # =========================
        # 기둥
        # =========================
        elif choice == "2":

            width = float(input("기둥 가로(m): ")) * 1000
            height = float(input("기둥 세로(m): ")) * 1000
            length = float(input("기둥 높이(m): "))
            count = int(input("기둥 개수: "))

            x_offset = draw_member(
                msp,
                "COLUMN",
                width,
                height,
                x_offset
            )

            save_member_data(
                "COLUMN",
                width,
                height,
                length,
                count
            )

            print("기둥 단면 추가 완료")

        # =========================
        # 슬래브
        # =========================
        elif choice == "3":

            width = float(input("슬래브 가로(m): ")) * 1000
            height = float(input("슬래브 두께(m): ")) * 1000
            length = float(input("슬래브 세로(m): "))
            count = int(input("슬래브 개수: "))

            x_offset = draw_member(
                msp,
                "SLAB",
                width,
                height,
                x_offset
            )

            save_member_data(
                "SLAB",
                width,
                height,
                length,
                count
            )

            print("슬래브 단면 추가 완료")

        # =========================
        # 저장 후 종료
        # =========================
        elif choice == "4":

            # DXF 저장
            doc.saveas(full_path)

            print("\n=== 도면 저장 완료 ===")
            print(f"저장 위치: {full_path}")

            # 물량표 저장
            save_quantity_report(path, filename)

            break

        else:
            print("잘못된 입력입니다.")


# =========================
# 프로그램 실행
# =========================
main()
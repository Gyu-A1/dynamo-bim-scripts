import ezdxf

# 기둥 크기 입력
width = 500   # mm
height = 500  # mm

# DXF 파일 생성
doc = ezdxf.new()
msp = doc.modelspace()

# 기둥 단면 사각형 그리기
msp.add_lwpolyline(
    [(0, 0), (width, 0), (width, height), (0, height)],
    close=True
)

# 중심선 (십자)
msp.add_line((width/2, 0), (width/2, height))
msp.add_line((0, height/2), (width, height/2))

# 텍스트 라벨
msp.add_text(
    f"C1 - {width}x{height}",
    dxfattribs={"height": 30, "insert": (width/2, -60)}
)

doc.saveas("column_section.dxf")
print("column_section.dxf 저장 완료")




'''

# ezdxf 라는 도구 상자? 같은 거를 가져올게
import ezdxf

# 높이와 너비를 설정
width = 500
height = 500

# ezdxf 라이브러리에서 새로운 파일 생성 / doc에 저장? 사실 이부분 잘 모르겠어
doc = ezdxf.new()
msp = doc.modelspace()

# 사각형 그리기
msp.add_lwpolyline(
    [(0, 0), (width, 0), (width, height), (0, height)],
    close=True
)

# 각 좌표를 기준으로 십자선 그리기
msp.add_line((width/2, 0), (width/2, height))
msp.add_line((0, height/2), (width, height/2))

# 텍스트 추가? => 세세한 부분을 잘 모름
msp.add_text(
    f"C1 - {width}x{height}",
    dxfattribs={"height": 30, "insert": (width/2, -60)}
)

# "column_section.dxf" 라는 이름으로 파일 저장
doc.saveas("column_section.dxf")
print("column_section.dxf 저장 완료")
'''
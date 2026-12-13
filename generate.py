"""Build deterministic ITBench-VI practice pairs. No model calls or customer data."""
import json
import random
from pathlib import Path
from datetime import datetime, timedelta

ROOT = Path(__file__).parent
SEEDS = [
    ("tickets","Nhật ký có bốn dòng mang mã T01, T02, T02, T03. Có bao nhiêu ticket khác nhau? Giải thích trong một câu.",
     "Có 3 ticket vì chỉ tính một lần cho mỗi mã T01, T02 và T03.","Có 4 ticket vì mỗi dòng là một yêu cầu khác nhau.","A","T02 appears twice. Counting rows overstates the number of tickets.","T02 xuất hiện hai lần. Đếm số dòng sẽ tính dư một ticket."),
    ("support","Một người không in được, đồng nghiệp vẫn in bình thường. Hãy chọn bước kiểm tra đầu tiên.",
     "Thay máy in ngay vì phần cứng đã hỏng.","Kiểm tra máy in được chọn và hàng đợi trên máy bị lỗi trước.","B","Other users can print. A local check is a lower-impact first step.","Đồng nghiệp vẫn in được. Kiểm tra máy người dùng trước sẽ ít ảnh hưởng hơn."),
    ("translation","Dịch sang tiếng Việt và giữ nguyên mức độ chắc chắn: The app may restart.",
     "Ứng dụng chắc chắn sẽ khởi động lại.","Ứng dụng không thể khởi động lại.","neither","Both lose the uncertainty in “may”. Use “Ứng dụng có thể khởi động lại.”","Cả hai làm mất sắc thái phỏng đoán. Dịch đúng là “Ứng dụng có thể khởi động lại.”"),
    ("python","Với xs = [0, '', 2], hãy loại đúng chuỗi rỗng, giữ lại số 0.",
     "[x for x in xs if x != '']","list(filter(lambda x: x != '', xs))","tie","Both compare explicitly with the empty string and retain zero.","Hai cách đều so sánh trực tiếp với chuỗi rỗng và giữ số 0."),
    ("support","Người dùng báo “không vào được ứng dụng”. Chưa có ảnh hay mã lỗi. Nên hỏi gì?",
     "Bạn có thể chép thông báo lỗi và cho biết bước nào bị dừng không? Hãy ẩn thông tin cá nhân.","Tài khoản của bạn đã bị khóa. Hãy tạo tài khoản khác.","A","B asserts a cause without evidence. A asks for reproducible details.","B kết luận khi chưa có dữ kiện. A hỏi thêm thông tin để tái hiện lỗi."),
    ("translation","Dịch “Click Retry to continue” và giữ nguyên tên nút Retry.",
     "Nhấn Thử lại để tiếp tục.","Nhấn Retry để tiếp tục.","B","A translates the button label despite an explicit constraint.","A dịch cả tên nút trái với yêu cầu."),
    ("tickets","T1 mở 08:00, đóng 09:00 rồi mở lại 09:20. T2 đóng 09:10. Lúc 09:30 còn bao nhiêu ticket mở?",
     "Không còn vì cả hai đều có sự kiện đóng.","Còn hai vì mỗi mã từng xuất hiện trong nhật ký.","neither","Use the latest event per ID. Only T1 remains open.","Lấy sự kiện cuối mỗi mã. Chỉ T1 còn mở."),
    ("python","Cho d = {'n': 0}. Biểu thức nào trả về 0 nếu khóa tồn tại và chỉ dùng 9 khi khóa n vắng mặt?",
     "d.get('n', 9)","d.get('n') or 9","A","Zero is falsy, so B incorrectly returns 9.","Số 0 có giá trị logic sai nên B trả về 9."),
    ("support","Viết thông báo dưới 15 từ cho việc bảo trì Wi-Fi từ 14:00 đến 14:30.",
     "Bảo trì Wi-Fi từ 14:00 đến 14:30.","Wi-Fi được bảo trì trong khoảng 14:00–14:30.","tie","Both preserve the service, time range and word limit.","Cả hai giữ đúng dịch vụ, thời gian và giới hạn từ."),
    ("translation","Dịch “Do not unplug the device until the update finishes.”",
     "Rút thiết bị trước khi cập nhật xong.","Không rút thiết bị cho đến khi cập nhật hoàn tất.","B","A reverses the instruction and could interrupt the update.","A đảo ngược chỉ dẫn và có thể làm gián đoạn cập nhật."),
    ("python","Trong Python, list(range(2, 8, 2)) cho kết quả nào?",
     "[2, 4, 6, 8]","[2, 4, 6]","B","The upper bound is excluded.","Cận trên 8 không được lấy."),
    ("support","Người dùng gửi yêu cầu khôi phục tệp. Chưa rõ tên tệp hay thời điểm bị mất. Đâu là phản hồi phù hợp?",
     "Cho tôi biết tên tệp, vị trí và lần cuối nhìn thấy tệp để kiểm tra bản sao lưu.","Tôi đảm bảo khôi phục đủ mọi tệp trong 5 phút.","A","B promises a result before confirming any recoverable copy.","B cam kết kết quả khi chưa xác minh có bản sao khôi phục được.")
]


def build():
    rows = list(SEEDS)
    rng = random.Random(2026)
    for i in range(11):
        a, b, c = 2+i, 7+i*2, 18+i*4
        start = datetime(2026,1,1,8+i,52)
        end = start + timedelta(minutes=c)
        values = [a,b,b,c]
        rng.shuffle(values)
        examples = [
            ("tickets",f"Ba ticket mất {a}, {b}, {c} phút. Trung vị là bao nhiêu?",b,(a+b+c)/3,"Middle value after sorting","Giá trị ở giữa sau khi sắp xếp"),
            ("tickets",f"Đầu ca có {b} ticket mở, nhận thêm {c}, đóng {a}. Cuối ca còn bao nhiêu?",b+c-a,b+c,f"{b} + {c} − {a}",f"{b} + {c} − {a}"),
            ("tickets",f"Ticket mở {start:%H:%M}, đóng {end:%H:%M} cùng ngày. Tổng số phút?",c,c+60,"Subtract start from end, including the hour change","Lấy giờ kết thúc trừ giờ bắt đầu, tính cả lần đổi giờ"),
            ("tickets",f"Thời gian xử lý là {values} phút. Có bao nhiêu ticket vượt quá {b} phút?",1,3,f"Only {c} is strictly greater than {b}",f"Chỉ {c} lớn hơn hẳn {b}"),
            ("python",f"Python trả về gì cho {values}[1:3]?",values[1:3],values[1:4],"Stop index 3 is excluded","Không lấy chỉ số 3"),
            ("python",f"Trong Python, divmod({c}, {b}) bằng bao nhiêu?",divmod(c,b),divmod(c,b)[::-1] if c//b!=c%b else (c//b+1,c%b),"Quotient first, remainder second","Thương nguyên đứng trước, số dư đứng sau"),
            ("python",f"Python trả về gì cho sorted(set({values}))?",sorted(set(values)),sorted(values),"The set removes duplicates","Tập hợp loại phần tử lặp"),
            ("support",f"Còn {c} GB trống. Cần giữ lại {a} GB. Lưu được tối đa bao nhiêu tệp {b} GB?",(c-a)//b,(c-a)//b+1,f"Floor of ({c} − {a}) / {b}",f"Lấy phần nguyên của ({c} − {a}) / {b}")]
        for category,prompt,right,wrong,en,vi in examples:
            x,y=str(right),str(round(wrong,2) if isinstance(wrong,float) else wrong)
            assert x!=y
            label=rng.choice(['A','B'])
            rows.append((category,prompt,x if label=='A' else y,y if label=='A' else x,label,f"{en} → {x}.",f"{vi} → {x}."))
    return [dict(id=f"IT-{j:03}",category=k,prompt=q,A=a,B=b,key=w,en=e,vi=v)
            for j,(k,q,a,b,w,e,v) in enumerate(rows,1)]


if __name__ == "__main__":
    data=json.dumps(build(),ensure_ascii=False,indent=2)
    (ROOT/'lab'/'bank.js').write_text('const bank = '+data+';\n',encoding='utf8')

""" 
1.endpoint hiện tại trong source code là /student
2. lí do khi gọi GET /student lại có lỗi 404 not found: Tại vì tester họi GET /students trong khi đó code endpoint không có s
3. Lí do endpoint /student chưa phù hợp với yêu cầu lấy danh sách sinh viên: do yêu cầu không khớp với endpoint
4. Lí do dòng return students[0] chưa dúng với yêu cầu nghiệp vụ: do để index là 0 trong khi yêu cầu là trả về toàn bộ sinh viên
5. API theo đúng yêu cầu khách hàng nên có đường dẫn là GET /student


"""

from fastapi import FastAPI

app = FastAPI()
students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]
@app.get("/student")
def get_student():
    return students
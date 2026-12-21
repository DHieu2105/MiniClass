INSERT INTO users (username, password_hash, role, email)
VALUES
    ('admin', 'demo_hash_01', 'admin', 'admin@example.com'),
    ('teacher', 'demo_hash_02', 'admin', 'teacher@example.com'),
    ('hieu', 'demo_hash_03', 'student', 'hieu@example.com'),
    ('duy', 'demo_hash_04', 'student', 'duy@example.com'),
    ('bao', 'demo_hash_05', 'student', 'bao@example.com'),
    ('tuan', 'demo_hash_06', 'student', 'tuan@example.com'),
    ('phong', 'demo_hash_07', 'student', 'phong@example.com'),
    ('nam', 'demo_hash_08', 'student', 'nam@example.com'),
    ('linh', 'demo_hash_09', 'student', 'linh@example.com'),
    ('mai', 'demo_hash_10', 'student', 'mai@example.com'),
    ('an', 'demo_hash_11', 'student', 'an@example.com'),
    ('minh', 'demo_hash_12', 'student', 'minh@example.com')
RETURNING id, username, role;


INSERT INTO students
(user_id, student_code, full_name, date_of_birth, phone, gpa)
VALUES
    ((SELECT id FROM users WHERE username = 'hieu'),
    'SV001', 'Đức Hiếu', '2005-03-15', '0900000001', 3.75),

    ((SELECT id FROM users WHERE username = 'duy'),
    'SV002', 'Minh Duy', '2005-06-20', '0900000002', 3.20),

    ((SELECT id FROM users WHERE username = 'bao'),
    'SV003', 'Quốc Bảo', '2004-08-10', '0900000003', 2.85),

    ((SELECT id FROM users WHERE username = 'tuan'),
    'SV004', 'Anh Tuấn', '2005-01-25', '0900000004', 3.50),

    ((SELECT id FROM users WHERE username = 'phong'),
    'SV005', 'Đình Phong', '2004-11-12', '0900000005', 2.40),

    ((SELECT id FROM users WHERE username = 'nam'),
    'SV006', 'Hoài Nam', '2005-09-18', '0900000006', 1.85),

    ((SELECT id FROM users WHERE username = 'linh'),
    'SV007', 'Khánh Linh', '2005-04-30', '0900000007', 3.95),

    ((SELECT id FROM users WHERE username = 'mai'),
    'SV008', 'Thanh Mai', '2004-07-22', '0900000008', 3.60),

    ((SELECT id FROM users WHERE username = 'an'),
    'SV009', 'Bình An', '2005-12-05', '0900000009', 2.95),

    ((SELECT id FROM users WHERE username = 'minh'),
    'SV010', 'Quang Minh', '2005-05-14', NULL, NULL);


INSERT INTO courses
(course_code, course_name, credits, capacity, tuition)
VALUES
    ('PY01', 'Lập trình Python', 3, 40, 1500000),
    ('DB01', 'Cơ sở dữ liệu', 3, 35, 1800000),
    ('WEB01', 'Lập trình Web', 4, 30, 2400000),
    ('JS01', 'JavaScript', 3, 40, 1500000),
    ('AI01', 'Trí tuệ nhân tạo', 4, 25, 2800000),
    ('ML01', 'Machine Learning', 4, 25, 3000000),
    ('OS01', 'Hệ điều hành', 3, 40, 1600000),
    ('NET01', 'Mạng máy tính', 2, 45, 1200000);


INSERT INTO enrollments (student_id, course_id)
SELECT s.id, c.id
FROM (
    VALUES
        ('SV001', 'PY01'),
        ('SV001', 'DB01'),
        ('SV001', 'WEB01'),
        ('SV001', 'AI01'),

        ('SV002', 'PY01'),
        ('SV002', 'DB01'),
        ('SV002', 'JS01'),

        ('SV003', 'PY01'),
        ('SV003', 'OS01'),

        ('SV004', 'DB01'),
        ('SV004', 'WEB01'),
        ('SV004', 'ML01'),

        ('SV005', 'PY01'),
        ('SV005', 'JS01'),

        ('SV006', 'OS01'),
        ('SV006', 'DB01'),

        ('SV007', 'PY01'),
        ('SV007', 'DB01'),
        ('SV007', 'AI01'),
        ('SV007', 'ML01'),

        ('SV008', 'WEB01'),
        ('SV008', 'JS01'),
        ('SV008', 'AI01'),

        ('SV009', 'PY01'),
        ('SV009', 'OS01')
) AS data(student_code, course_code)
JOIN students s
    ON s.student_code = data.student_code
JOIN courses c
    ON c.course_code = data.course_code;


INSERT INTO posts (author_id, title, content)
VALUES
    ((SELECT id FROM users WHERE username = 'admin'),
    'Thông báo lịch học',
    'Sinh viên kiểm tra lịch học mới.'),

    ((SELECT id FROM users WHERE username = 'admin'),
    'Thông báo học phí',
    'Sinh viên hoàn thành học phí đúng hạn.'),

    ((SELECT id FROM users WHERE username = 'teacher'),
    'Lịch kiểm tra Python',
    'Kiểm tra vào thứ Hai tuần tới.'),

    ((SELECT id FROM users WHERE username = 'teacher'),
    'Bài tập PostgreSQL',
    'Hoàn thành bài tập CRUD.'),

    ((SELECT id FROM users WHERE username = 'admin'),
    'Đăng ký môn học',
    'Hệ thống đã mở đăng ký môn học.');
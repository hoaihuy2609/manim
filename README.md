# Cyclotron Animation - Manim Project

Dự án mô phỏng máy gia tốc hạt Cyclotron sử dụng Manim Community.

## 📝 Mô tả

Animation minh họa nguyên lý hoạt động của máy gia tốc hạt Cyclotron, bao gồm:
- Chuyển động của hạt proton trong từ trường
- Điện trường giữa hai Dee
- Công thức tính bán kính quỹ đạo: R = mv / |q|B
- Hiệu ứng visual đẹp mắt với glow effects

## 🎬 Video Demo

Video được render ở 2 chất lượng:
- **720p30**: `media/videos/cyclotron_r1/720p30/CyclotronChuanChiR1.mp4`
- **1080p60**: `media/videos/cyclotron_r1/1080p60/CyclotronChuanChiR1.mp4`

## 🚀 Cài đặt

### Yêu cầu
- Python 3.8+
- Manim Community v0.19.2+

### Cài đặt dependencies

```bash
# Sử dụng uv (khuyến nghị)
uv sync

# Hoặc sử dụng pip
pip install manim
```

## 💻 Sử dụng

### Render video chất lượng trung bình (720p)
```bash
manim -qm cyclotron_r1.py CyclotronChuanChiR1
```

### Render video chất lượng cao (1080p60fps)
```bash
manim -qh cyclotron_r1.py CyclotronChuanChiR1
```

### Render video chất lượng 4K
```bash
manim -qk cyclotron_r1.py CyclotronChuanChiR1
```

### Preview trong cửa sổ
```bash
manim -p cyclotron_r1.py CyclotronChuanChiR1
```

## 📁 Cấu trúc project

```
manimations/
├── cyclotron_r1.py          # File animation chính
├── README.md                 # File này
├── pyproject.toml           # Dependencies
├── uv.lock                  # Lock file
└── media/                   # Thư mục output
    └── videos/
        └── cyclotron_r1/
            ├── 720p30/      # Video 720p
            └── 1080p60/     # Video 1080p
```

## 🎨 Tính năng

- ✅ Background xanh đậm nghệ thuật (#0a0e27)
- ✅ Màu sắc chủ đạo: GOLD
- ✅ Hiệu ứng glow cho các thành phần quan trọng
- ✅ 7 mũi tên điện trường màu vàng
- ✅ Animation mượt mà với smooth easing
- ✅ Font Times New Roman cho công thức
- ✅ Tiêu đề tiếng Việt: "Hạt đi vào bên trong Dee lần đầu tiên"

## 🔧 Tùy chỉnh

Bạn có thể chỉnh sửa các thông số trong file `cyclotron_r1.py`:

```python
# Màu sắc
ART_COLOR = GOLD              # Màu chủ đạo
self.camera.background_color = "#0a0e27"  # Màu nền

# Kích thước máy
R_dee = 2.5                   # Bán kính Dee
gap = 0.6                     # Khoảng cách giữa 2 Dee

# Số lượng mũi tên điện trường
for y in np.linspace(-1.2, 1.2, 7):  # 7 mũi tên
```

## 📚 Tài liệu tham khảo

- [Manim Community Documentation](https://docs.manim.community/)
- [Manim Community GitHub](https://github.com/ManimCommunity/manim)

## 👤 Tác giả

Được tạo với sự hỗ trợ của Google AI Studio (Gemini)

## 📄 License

MIT License - Tự do sử dụng và chỉnh sửa

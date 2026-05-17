import numpy as np
import matplotlib.pyplot as plt
import os
import sys

# Cố định random seed để kết quả có tính tái lập 
np.random.seed(42)

# Mức nhiễu Gaussian sigma=0.05 được chọn để mô phỏng sai số GPS thực tế 
sigma = 0.05  

def add_noise(points):
    """Hàm thêm nhiễu trắng Gaussian vào tọa độ x, y của tập điểm"""
    return points + np.random.normal(0, sigma, points.shape)

def generate_npy_files(output_dir="."):
    """
    Tạo ma trận dữ liệu, lưu thành file .npy và trả về dữ liệu cùng đường dẫn.
    """
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

# =====================================================================
# KỊCH BẢN 1 (KC1): Đi thẳng + 1 vòng tròn r = 1 
# =====================================================================
    t_line1 = np.linspace(0, 3, 30) 
    line1_kc1 = np.column_stack((t_line1, np.zeros_like(t_line1)))

    t_circ1 = np.linspace(-np.pi/2, 3*np.pi/2, 80) 
    circ_kc1 = np.column_stack((3 + 1 * np.cos(t_circ1), 1 + 1 * np.sin(t_circ1)))

    t_line2 = np.linspace(3, 6, 30) 
    line2_kc1 = np.column_stack((t_line2, np.zeros_like(t_line2)))

    kc1_data = add_noise(np.vstack((line1_kc1, circ_kc1, line2_kc1)))
    np.save(os.path.join(output_dir, 'KC1.npy'), kc1_data) 

# =====================================================================
# KỊCH BẢN 2 (KC2): Đi thẳng + Hình số 8 (2 vòng lặp liên tiếp r = 0.8) 
# =====================================================================
    t_l1 = np.linspace(0, 2, 25) 
    line1_kc2 = np.column_stack((t_l1, np.zeros_like(t_l1)))

    t_c1 = np.linspace(-np.pi/2, 3*np.pi/2, 60) 
    circ1_kc2 = np.column_stack((2 + 0.8 * np.cos(t_c1), 0.8 + 0.8 * np.sin(t_c1)))

    t_c2 = np.linspace(np.pi/2, -3*np.pi/2, 60) 
    circ2_kc2 = np.column_stack((2 + 0.8 * np.cos(t_c2), -0.8 + 0.8 * np.sin(t_c2)))

    t_l2 = np.linspace(2, 4, 25) 
    line2_kc2 = np.column_stack((t_l2, np.zeros_like(t_l2)))

    kc2_data = add_noise(np.vstack((line1_kc2, circ1_kc2, circ2_kc2, line2_kc2)))
    np.save(os.path.join(output_dir, 'KC2.npy'), kc2_data)

# =====================================================================
# KỊCH BẢN 3 (KC3): Negative control (Chỉ có đường thẳng + Nhiễu GPS) 
# =====================================================================
    t_l3 = np.linspace(0, 6, 150)
    kc3_data = add_noise(np.column_stack((t_l3, np.zeros_like(t_l3))))
    np.save(os.path.join(output_dir, 'KC3.npy'), kc3_data)
    
    # Trả về 3 mảng data và đường dẫn thư mục
    return kc1_data, kc2_data, kc3_data, output_dir

# =====================================================================
# Chạy độc lập ĐỂ KIỂM TRA  
# =====================================================================
if __name__ == "__main__":
    # 1. Gọi hàm sinh dữ liệu
    kc1_data, kc2_data, kc3_data, output_path = generate_npy_files()
    print(f"Da sinh du lieu va luu tai: {os.path.abspath(output_path)}")

    # 2. Vẽ 3 hình trajectory
    scenarios = [
        (kc1_data, '#6666F6', '#2A2AF5', 'KC1: Đi thẳng + 1 vòng tròn ($r=1$)', 'KC1_trajectory.png'),
        (kc2_data, '#66CC66', '#228B22', 'KC2: Đi thẳng + hình số 8 ($r=0.8$)', 'KC2_trajectory.png'), # Xanh lá
        (kc3_data, '#FF6666', '#CC0000', 'KC3: Negative control', 'KC3_trajectory.png')  # Đỏ
    ]

    for data, fcolor, ecolor, title, filename in scenarios:
        plt.figure(figsize=(6, 5)) 
        
        # Dùng 'o' cho điểm rời rạc, thiết lập màu nền và màu viền
        plt.plot(data[:, 0], data[:, 1], 'o', markersize=5, 
                 markerfacecolor=fcolor, markeredgecolor=ecolor, 
                 alpha=0.85, label='Điểm GPS rời rạc')
                 
        plt.title(title)
        plt.xlabel('Tọa độ X (Mô phỏng Kinh độ)')
        plt.ylabel('Tọa độ Y (Mô phỏng Vĩ độ)')
        plt.axis('equal')
        plt.grid(True, linestyle='--', alpha=0.5)
        plt.legend(loc='upper right', fontsize=9) 
        plt.tight_layout()
        plt.savefig(filename, dpi=150) 
        plt.close()
        
    print("Da tao file .npy va luu hinh anh thanh cong.")

    # 3. Test import visualize.py
    print("\n>>> Dang import visualize.py")
    current_dir = os.path.dirname(os.path.abspath(__file__))
    sys.path.append(current_dir)
    
    try:
        import visualize
        print("   +  Import thanh cong!")
    except ImportError as e:
        print(f"   + [LOI IMPORT]: {e}")
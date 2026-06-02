# Biến toàn cục lưu tổng điểm hiện tại của khách hàng
total_points = 100

# Hàm cộng điểm thưởng
def add_reward_points(points_earned):
    # Cố gắng lấy tổng điểm cũ cộng thêm điểm mới
    global total_points 
    total_points = total_points + points_earned
    print("Đã cộng thêm", points_earned, "điểm.")
    return total_points
# Khách mua hàng được thưởng 50 điểm
add_reward_points(50)

# In ra kết quả
print("Tổng điểm hiện tại của khách hàng:", total_points)

"""
    - Là biến cục bộ
    - Do chưa khai báo bên trong hàm nên sẽ bị hiểu mặc định là biến cục bộ
    - Không bị lỗi
"""
# total_points = 100

# def caculated_new_points(current_points,points_earned) :
#     return current_points + points_earned 

# total_points = caculated_new_points(total_points,50)
# print('Tổng điểm : ',total_points)
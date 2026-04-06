import numpy as np
import matplotlib.pyplot as plt

def simulate_probe_and_strike(n_tosses=500000, initial_bankroll=10000):
    tosses = np.random.choice(['H', 'T'], size=n_tosses)
    bankroll = initial_bankroll
    history = [bankroll]
    
    # Cấu hình chiến thuật
    target = "HHT"
    wait_period = 10
    commission_rate = 0.005  # Phí sàn 0.5%
    
    probe_bet = 10   # Cược dò đường
    strike_bet = 100 # Cược đánh bồi
    
    current_base_bet = probe_bet
    consecutive_losses = 0
    
    i = wait_period
    wins = 0
    losses = 0
    total_commission = 0

    while i < n_tosses - 3:
        # Kiểm tra 10 lần tung gần nhất
        last_10 = "".join(tosses[i-wait_period:i])
        
        if target not in last_10:
            # Bắt đầu 1 chuỗi cược mới (tối đa 3 ván)
            cycle_won = False
            
            # --- VÁN 1 (Cược H) ---
            if tosses[i] == 'H':
                payout1 = current_base_bet * 2
                fee1 = payout1 * commission_rate
                bankroll += (current_base_bet - fee1)
                total_commission += fee1
                
                # --- VÁN 2 (Gấp thếp, cược H) ---
                i += 1
                bet2 = payout1 - fee1
                if tosses[i] == 'H':
                    payout2 = bet2 * 2
                    fee2 = payout2 * commission_rate
                    bankroll += (bet2 - fee2)
                    total_commission += fee2
                    
                    # --- VÁN 3 (Gấp thếp, cược T) ---
                    i += 1
                    bet3 = payout2 - fee2
                    if tosses[i] == 'T':
                        payout3 = bet3 * 2
                        fee3 = payout3 * commission_rate
                        bankroll += (bet3 - fee3)
                        total_commission += fee3
                        
                        cycle_won = True
                        wins += 1
                    else:
                        bankroll -= bet3 # Thua ván 3
                        losses += 1
                else:
                    bankroll -= bet2 # Thua ván 2
                    losses += 1
            else:
                bankroll -= current_base_bet # Thua ván 1
                losses += 1
            
            # CẬP NHẬT TRẠNG THÁI SAU 1 CHUỖI CƯỢC
            if cycle_won:
                # Nếu thắng trọn chuỗi, reset lại chiến thuật dò đường
                consecutive_losses = 0
                current_base_bet = probe_bet
            else:
                # Nếu thua, tăng bộ đếm. Thua 2 lần thì nâng cược lên 100
                consecutive_losses += 1
                if consecutive_losses >= 2:
                    current_base_bet = strike_bet
            
            i += 1 # Tiến lên 1 bước để bắt đầu đợi 10 lần hụt mới
        else:
            i += 1
            
        history.append(bankroll)
        if bankroll <= 0:
            print(f"--- CHÁY TÀI KHOẢN TẠI BƯỚC {i} ---")
            break

    return history, wins, losses, total_commission

# Chạy mô phỏng
print("Đang chạy mô phỏng với chiến thuật Probe & Strike...")
history, wins, losses, fees = simulate_probe_and_strike()

# Vẽ biểu đồ
plt.figure(figsize=(12, 6))
plt.plot(history, label='Bankroll (Chiến thuật 10-100)', color='darkorange', linewidth=1)
plt.axhline(y=10000, color='red', linestyle='--', label='Vốn ban đầu')
plt.title('Backtest: Dò đường 10, Đánh bồi 100 (Có phí sàn 0.5%)')
plt.xlabel('Thời gian (Số lần khớp điều kiện cược)')
plt.ylabel('Tài khoản (Đơn vị)')
plt.legend()
plt.grid(alpha=0.3)
plt.show()

print(f"Kết quả tài khoản cuối cùng: {history[-1]:.2f}")
print(f"Tổng phí sàn nhà cái đã thu: {fees:.2f}")
print(f"Số lần thắng trọn chuỗi HHT: {wins}")
print(f"Số lần thua chuỗi: {losses}")
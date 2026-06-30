import logging

# Configure logging
logging.basicConfig(level=logging.INFO)

def calculate_net_profit_margin(net_profit, sales):
    if sales == 0:
        return None
    return (net_profit / sales) * 100

def calculate_operating_profit_margin(op, sales, opm_percentage):
    if sales == 0:
        return None
    computed_opm = (op / sales) * 100
    
    # Cross-check and log if difference > 1%
    if abs(computed_opm - opm_percentage) > 1:
        logging.warning(f"OPM mismatch: Computed {computed_opm:.2f}% vs Provided {opm_percentage}%")
    
    return computed_opm

def calculate_roe(net_profit, equity_capital, reserves):
    equity_and_reserves = equity_capital + reserves
    if equity_and_reserves <= 0:
        return None
    return (net_profit / equity_and_reserves) * 100

def calculate_roce(ebit, equity, reserves, borrowings, broad_sector):
    total_capital = equity + reserves + borrowings
    if total_capital <= 0:
        return None
    
    roce = (ebit / total_capital) * 100
    
    # Financials sector logic
    if broad_sector == "Financials":
        # Implementation for sector-relative benchmark would go here
        return f"Sector-relative ROCE calculation for Financials"
    
    return roce

def calculate_roa(net_profit, total_assets):
    if total_assets == 0:
        return None
    return (net_profit / total_assets) * 100

if __name__ == "__main__":
    print("--- Running Basic Tests ---")
    print(f"Net Profit Margin: {calculate_net_profit_margin(50, 200)}%")
    print(f"ROE: {calculate_roe(50, 400, 100)}%")
    print(f"ROCE (Non-Financial): {calculate_roce(60, 300, 100, 200, 'Tech')}%")
    print(f"ROCE (Financial): {calculate_roce(60, 300, 100, 200, 'Financials')}")
    
    # Testing OPM mismatch
    calculate_operating_profit_margin(20, 100, 25.0)
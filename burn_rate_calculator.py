"""Burn Rate Calculator — how long will a startup's cash last?"""
import sys
from datetime import date


def runway_months(cash, burn, revenue=0.0):
    net_burn = burn - revenue
    if net_burn <= 0:
        return None, net_burn
    return cash / net_burn, net_burn


def demo():
    cash, burn, revenue = 1200000.0, 150000.0, 40000.0
    months, net = runway_months(cash, burn, revenue)
    print("=== Burn Rate Calculator (demo) ===")
    print(f"Cash in bank:   Rs {cash:,.0f}")
    print(f"Monthly spend:  Rs {burn:,.0f}")
    print(f"Monthly revenue: Rs {revenue:,.0f}")
    print(f"Net burn:       Rs {net:,.0f}/month")
    print(f"Runway:         {months:.1f} months")
    print(f"Cash runs out around: month {int(months)} from now")
    print("Tip: raise runway above 12 months before hiring.")


def main():
    if "--demo" in sys.argv:
        demo()
        return
    print("=== Burn Rate Calculator ===")
    cash = float(input("Cash in bank (Rs): "))
    burn = float(input("Monthly expenses (Rs): "))
    revenue = float(input("Monthly revenue (Rs, 0 if none): ") or 0)
    months, net = runway_months(cash, burn, revenue)
    if months is None:
        print("Great news — revenue covers expenses. You are cash-flow positive!")
        return
    print(f"\nNet burn: Rs {net:,.2f}/month")
    print(f"Runway: {months:.1f} months")
    if months < 6:
        print("WARNING: less than 6 months of runway — cut costs or raise funds now.")
    elif months < 12:
        print("Caution: under 12 months — start fundraising soon.")
    else:
        print("Healthy runway. Keep growing.")


if __name__ == "__main__":
    main()

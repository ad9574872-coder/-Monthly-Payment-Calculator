from decimal import Decimal, getcontext, ROUND_HALF_UP

# Set precision for financial calculations
getcontext().prec = 10

class LoanCalculator:
    """A precise loan calculator using Decimal for financial accuracy"""

    def __init__(self, principal, annual_rate, years):
        self.principal = Decimal(str(principal))
        self.annual_rate = Decimal(str(annual_rate))
        self.years = int(years)
        self.monthly_rate = self.annual_rate / Decimal('12')
        self.total_payments = self.years * 12

    def calculate_monthly_payment(self):
        """Calculate monthly payment using precise decimal arithmetic"""
        if self.annual_rate == 0:
            return (self.principal / Decimal(self.total_payments)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)

        r = self.monthly_rate
        n = Decimal(self.total_payments)
        factor = (Decimal('1') + r) ** n
        monthly_payment = self.principal * (r * factor) / (factor - Decimal('1'))
        return monthly_payment.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)

    def generate_amortization_schedule(self, months=12):
        """Generate amortization schedule for the first few months"""
        monthly_payment = self.calculate_monthly_payment()
        balance = self.principal
        schedule = []

        for payment_num in range(1, min(months + 1, self.total_payments + 1)):
            interest_payment = (balance * self.monthly_rate).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
            principal_payment = monthly_payment - interest_payment
            balance -= principal_payment

            schedule.append({
                'payment': payment_num,
                'monthly_payment': monthly_payment,
                'interest': interest_payment,
                'principal': principal_payment,
                'balance': balance.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
            })

        return schedule

    def total_interest_paid(self):
        """Calculate total interest paid over the life of the loan"""
        monthly_payment = self.calculate_monthly_payment()
        total_paid = monthly_payment * Decimal(self.total_payments)
        return (total_paid - self.principal).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)

# === Example Usage ===
if __name__ == "__main__":
    print("=== Loan Calculator Application ===")

    loans = [
        {"principal": "250000", "rate": "0.045", "years": 30, "description": "30-year mortgage"},
        {"principal": "25000", "rate": "0.0675", "years": 5, "description": "5-year car loan"},
        {"principal": "50000", "rate": "0", "years": 10, "description": "Interest-free loan"}
    ]

    for loan in loans:
        print(f"\n{loan['description']}")
        print("-" * 50)

        calc = LoanCalculator(loan["principal"], loan["rate"], loan["years"])
        monthly = calc.calculate_monthly_payment()
        total_interest = calc.total_interest_paid()

        print(f"Loan Amount: ${calc.principal:,}")
        print(f"Monthly Payment: ${monthly}")
        print(f"Total Interest Paid: ${total_interest:,}")
        print(f"Total Cost: ${(calc.principal + total_interest):,}")

        print("\nFirst 3 Payments:")
        print(f"{'Pmt':<4} {'Payment':<12} {'Interest':<10} {'Principal':<10} {'Balance':<12}")
        print("-" * 50)

        for payment in calc.generate_amortization_schedule(months=3):
            print(f"{payment['payment']:<4} "
                  f"${payment['monthly_payment']:<11} "
                  f"${payment['interest']:<9} "
                  f"${payment['principal']:<9} "
                  f"${payment['balance']:<11}")

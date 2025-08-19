class LoanReport:
    def generate(self, loans):
        return [f"{loan.user.name} -> {loan.item.title}" for loan in loans]

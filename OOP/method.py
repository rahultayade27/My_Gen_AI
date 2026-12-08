
class ShopperStop:
    def __init__(self, Section: str, BrandName: str, Dress: str, Target: int):
        self.Section = Section
        self.BrandName = BrandName
        self.Dress = Dress
        self.Target = Target

    def Brand(self):
        return (
            f"{self.Section} brand name is {self.BrandName}, "
            f"Dress type is {self.Dress}, "
            f"Brand target is {self.Target}"
        )


girlsSection = ShopperStop("Girls", "Peppermint", "Partywear", 500000)
BoysSection = ShopperStop("Boys", "Ruff", "Partywear", 1000000)

print(girlsSection.Brand())     
print(BoysSection.Brand())

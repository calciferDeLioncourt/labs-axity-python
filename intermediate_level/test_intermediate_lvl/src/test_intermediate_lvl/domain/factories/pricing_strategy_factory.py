from test_intermediate_lvl.domain.enums.pricing_strategy_type import (
    PricingStrategyType,
)
from test_intermediate_lvl.domain.pricing.black_friday_strategy import (
    BlackFridayPricingStrategy,
)
from test_intermediate_lvl.domain.pricing.cached_pricing_strategy import (
    CachedPricingStrategy,
)
from test_intermediate_lvl.domain.pricing.employee_pricing_strategy import (
    EmployeePricingStrategy,
)
from test_intermediate_lvl.domain.pricing.regular_pricing_strategy import (
    RegularPricingStrategy,
)
from test_intermediate_lvl.domain.pricing.vip_pricing_strategy import (
    VipPricingStrategy,
)


class PricingStrategyFactory:

    @staticmethod
    def create(
        strategy_type: PricingStrategyType,
    ):

        if strategy_type == PricingStrategyType.REGULAR:
            return CachedPricingStrategy(RegularPricingStrategy())

        if strategy_type == PricingStrategyType.VIP:
            return CachedPricingStrategy(VipPricingStrategy())

        if strategy_type == PricingStrategyType.EMPLOYEE:
            return CachedPricingStrategy(EmployeePricingStrategy())

        if strategy_type == PricingStrategyType.BLACK_FRIDAY:
            return CachedPricingStrategy(BlackFridayPricingStrategy())

        raise ValueError("Invalid pricing strategy")

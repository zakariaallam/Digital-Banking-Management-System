
from digital_banking_management_system.affectations.models import Affectation
from digital_banking_management_system.affectations.schemas import AffectationResponse


class AffectationMapper:

    @staticmethod
    def to_response(affectation: Affectation) -> AffectationResponse:
        return AffectationResponse.model_validate(affectation)

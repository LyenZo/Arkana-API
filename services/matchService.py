from repositories.matchRepository import MatchRepository
from datetime import datetime

class MatchService:
    @staticmethod
    def register_manual_match(data):
        # Validación: El ganador y el perdedor no pueden ser la misma persona
        if data['winner'] == data['loser']:
            raise ValueError("El ganador y el perdedor no pueden ser el mismo usuario.")

        # Procesamiento de fechas: 
        # Como envías strings desde curl, las convertimos a objetos datetime
        try:
            format_str = "%Y-%m-%d %H:%M:%S"
            start_dt = datetime.strptime(data['s_date'], format_str)
            end_dt = datetime.strptime(data['e_date'], format_str)
        except ValueError:
            raise ValueError("Formato de fecha inválido. Usa: YYYY-MM-DD HH:MM:SS")

        return MatchRepository.create(
            s_date=start_dt,
            e_date=end_dt,
            winner=data['winner'],
            loser=data['loser']
        )
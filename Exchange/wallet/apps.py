from django.apps import AppConfig


class WalletConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'wallet'

    def ready(self):
        import wallet.signals
          # Ensure default tokens exist
        from wallet.models import Token

        default_tokens = [
            {
                "name": "bitcoin",
                "symbol": "BTC",
                "actual_price": 0.0,
                "image": "bitcoin_icon.jpg",
            },
            {
                "name": "ethereum",
                "symbol": "ETH",
                "actual_price": 0.0,
                "image": "bitcoin_icon.jpg",
            },
            {
                "name": "tether",
                "symbol": "USDT",
                "actual_price": 0.0,
                "image": "bitcoin_icon.jpg",
            },
        ]

        for token_data in default_tokens:
            Token.objects.get_or_create(name=token_data["name"], defaults=token_data)

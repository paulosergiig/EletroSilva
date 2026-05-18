from django.conf import settings


def app_context(_request):
    return {
        "APP_DISPLAY_NAME": settings.APP_DISPLAY_NAME,
        "APP_SHORT_NAME": settings.APP_SHORT_NAME,
        "APP_THEME_COLOR": settings.APP_THEME_COLOR,
        "APP_BACKGROUND_COLOR": settings.APP_BACKGROUND_COLOR,
    }

import datetime
import logging

from django.http import HttpResponse
from django.shortcuts import render

logger = logging.getLogger(__name__)


def my_view(request):
    """
    Пример 1: демонстрация всех уровней логирования.
    Доступен по адресу /test/
    """
    logger.info('This is an information message.')
    logger.warning('This is a warning message.')
    logger.error('This is an error message.')
    return HttpResponse('Hello, world!')


def welcome_page(request):
    """
    Пример 2: домашняя страница, при каждом обращении к которой
    в файл warning.log (и в консоль) пишется сообщение уровня WARNING.
    Доступен по адресу /
    """
    logger.warning(
        'Homepage was accessed at ' + str(datetime.datetime.now()) + ' hours!'
    )
    return HttpResponse(
        "<h1>Welcome to web application development course 2023 (URFU/RTF) :)</h1>"
    )

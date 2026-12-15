class AppError(Exception):
    def __init__(self, messsage: str):
        self.message = messsage
        super().__init__(messsage)

class UserNotFound(AppError):
    def __init__(self, messsage):
        super().__init__(messsage)

class UserNotAuthenticated(AppError):
    def __init__(self, messsage):
        super().__init__(messsage)

class UserNotAuthorized(AppError):
    def __init__(self, messsage):
        super().__init__(messsage)

class InvalidCredentials(AppError):
    def __init__(self, messsage):
        super().__init__(messsage)

class UserAlreadyExist(AppError):
    def __init__(self, messsage):
        super().__init__(messsage)

class URLNotFoundOrExpired(AppError):
    def __init__(self, messsage):
        super().__init__(messsage)

class DatabaseUnavailable(AppError):
    def __init__(self, messsage):
        super().__init__(messsage)
class AppExceptionCase(Exception):
    
    def __init__(self, status_code: int, context: dict):
        self.exception_case = self.__class__.__name__
        self.status_code = status_code
        self.context = context
    
    def __str__(self):
        return (f"<AppException {self.exception_case} - "+ f"status_code={self.status_code} - context={self.context}>")
        
class AppException:
#Usuario
####################################################################################### 
    class CreateUser(AppExceptionCase):
        
        def __init__(self, context: dict = None):
            """
            Fallo creacion de Usuario
            """
            status_code = 500
            AppExceptionCase.__init__(self, status_code, context)
            
    class ReadAllUser(AppExceptionCase):
        
        def __init__(self, context: dict = None):
            """
            Fallo la lectura de todos los usuarios
            """
            status_code = 500
            AppExceptionCase.__init__(self, status_code, context)
            
    class ReadUserby_id(AppExceptionCase):
        
        def __init__(self, context: dict = None):
            """
            El Usuario no se encuentra
            """
            status_code = 500
            AppExceptionCase.__init__(self, status_code, context)
            
    class DeleteUserby_id(AppExceptionCase):
        
        def __init__(self, context: dict = None):
            """
            El Usuario ha ser eliminado no se encuentra registrado
            """
            status_code = 500
            AppExceptionCase.__init__(self, status_code, context)
            
    class Authenticate(AppExceptionCase):
        
        def __init__(self, context: dict = None):
            """
            El usuario no se puede autenticar
            """
            status_code = 500
            AppExceptionCase.__init__(self, status_code, context)            
            
    class PasswordRecovery(AppExceptionCase):
        
        def __init__(self, context: dict = None):
            """
            No puede restablecer la contraseña
            """
            status_code = 501
            AppExceptionCase.__init__(self, status_code, context)   
            
    class ResetPassword(AppExceptionCase):
        
        def __init__(self, context: dict = None):
            """
            No puede cambiar la contraseña
            """
            status_code = 500
            AppExceptionCase.__init__(self, status_code, context)
            
    class CambiarEmail(AppExceptionCase):
        
        def __init__(self, context: dict = None):
            """
            No puede cambiar el email
            """
            status_code = 500
            AppExceptionCase.__init__(self, status_code, context) 
            
    class CambiarContraseña(AppExceptionCase):
        
        def __init__(self, context: dict = None):
            """
            No puede cambiar la contraseña
            """
            status_code = 500
            AppExceptionCase.__init__(self, status_code, context)
#######################################################################################
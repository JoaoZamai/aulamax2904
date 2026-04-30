from Case_2_Aula2904.repository.usuario_repository import UsuarioRepository
from Case_2_Aula2904.service.usuario_service import UsuarioService
from Case_2_Aula2904.controller.usuario_controller import UsuarioController
from usuario_view_web import UsuarioViewWeb


def main():
    repository = UsuarioRepository()
    service = UsuarioService(repository)
    controller = UsuarioController(service)
    view_web = UsuarioViewWeb(controller)

    view_web.run()


if __name__ == "__main__":
    main()

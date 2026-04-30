from flask import Flask, jsonify, render_template
from Case_2_Aula2904.view.usuario_view_web import UsuarioViewWeb as BaseUsuarioViewWeb


class UsuarioViewWeb(BaseUsuarioViewWeb):
    def __init__(self, controller):
        super().__init__(controller)
        self.app.template_folder = 'templates'
        self._configurar_rotas_html()
    
    def _configurar_rotas_html(self):
        @self.app.route("/", methods=["GET"])
        def index():
            return render_template('index.html')

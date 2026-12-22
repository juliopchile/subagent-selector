.DEFAULT_GOAL := help
.PHONY: help actualizar descargar tablas novedades check

help: ## Muestra los comandos
	@grep -hE '^[a-z]+:.*## ' $(MAKEFILE_LIST) | awk -F ':.*## ' '{printf "  %-12s %s\n", $$1, $$2}'

actualizar: descargar tablas check ## Baja los datos, rehace las tablas y comprueba

descargar: ## Baja los datos a data/ (fuera de git)
	@python3 tools/selector.py descargar

tablas: ## Rehace las tablas de la skill con config/ y data/
	@python3 tools/selector.py tablas

novedades: ## Gratuitos de OpenCode que faltan o sobran en config/acceso.json
	@python3 tools/selector.py novedades

check: ## Tests y, si hay datos, que las tablas estén al día
	@python3 -m unittest discover -s tests
	@if [ -f data/fecha.json ]; then python3 tools/selector.py revisar; else echo "sin data/: no se revisan las tablas"; fi

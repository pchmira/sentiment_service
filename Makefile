APP=app.main:app
PORT=8000
POETRY=poetry run

run:  ##@Run Start development server
	@${POETRY} uvicorn ${APP} --reload --port ${PORT}

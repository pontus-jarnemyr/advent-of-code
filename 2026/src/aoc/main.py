import typer
from aoc.day_1 import app as day_1_app
from aoc.day_2 import app as day_2_app

from aoc.day_4 import app as day_4_app
from aoc.day_6 import app as day_6_app


app = typer.Typer()
app.add_typer(day_1_app)
app.add_typer(day_2_app)
app.add_typer(day_4_app)
app.add_typer(day_6_app)



if __name__ == "__main__":
    app()

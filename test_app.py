from app import add,greet
app = Flask(__name__)

def test_add():
    assert add(2,3) == 5
def test_greet():
    assert add("World") == "Hello, World"
import sys
from os.path import dirname, abspath

# Add the project root directory to sys.path
sys.path.insert(0, dirname(dirname(abspath(__file__))))

from blackboard import create_app
from blackboard.routes import *

app = create_app()

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
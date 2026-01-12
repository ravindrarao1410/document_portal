from setuptools import setup, find_packages

setup(
    name="document_portal",
    author="Ravindra",
    version="0.1",
    packages=find_packages(),
    )
# This setup script is for a Flask application named "document_portal".
# It specifies the package name, version, and required dependencies.
# The dependencies include Flask for the web framework, Flask-Cors for handling CORS,
# python-dotenv for environment variable management, pymongo for MongoDB interaction,
# and dnspython for DNS handling in MongoDB connections.
# The find_packages() function automatically discovers all packages and subpackages in the project. 
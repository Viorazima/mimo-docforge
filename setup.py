from setuptools import setup, find_packages

setup(
    name="mimo-docforge",
    version="0.3.0",
    author="Viorazima",
    description="AI-Powered Enterprise Documentation Platform powered by Xiaomi MiMo",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    packages=find_packages(),
    python_requires=">=3.10",
    install_requires=[
        "fastapi>=0.100.0",
        "uvicorn>=0.23.0",
        "pydantic>=2.0.0",
        "rich>=13.0.0",
    ],
    entry_points={
        "console_scripts": [
            "mimo-docforge=mimo_docforge.cli:main",
        ],
    },
)

from setuptools import setup, find_packages

setup(
    name="dataproc",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "dask[dataframe]==2024.8.0",
        "pandas==2.2.2",
        "pyarrow==16.1.0",
        "flask==3.0.3",
        "click==8.1.7",
    ],
    entry_points={
        "console_scripts": [
            "dataproc=src.cli:main",
        ],
    },
    python_requires=">=3.9",
)

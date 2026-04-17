from setuptools import setup, find_packages

setup(
    name="glycoRNA_annotation",
    version="0.1.0",
    description="A BED-based glycoRNA annotation pipeline",
    author="your name",
    packages=find_packages(),
    include_package_data=True,
    install_requires=[],
    entry_points={
        "console_scripts": [
            "glycoRNA_annotation=glycoRNA_annotation.cli:main"
        ]
    },
)
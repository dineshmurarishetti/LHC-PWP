from setuptools import setup, find_packages

setup(
    name="signal_ICT_Dinesh_Murarishetti_92400133046",  # project name on TestPyPI
    version="0.1",
    description="Signal Generation and Operations (unitary, trig, operations)",
    author="Dinesh_Murarishetti",
    author_email="your.email@example.com",
    packages=find_packages(),
    install_requires=["numpy", "matplotlib"],
    classifiers=[
        "Programming Language :: Python :: 3",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
)

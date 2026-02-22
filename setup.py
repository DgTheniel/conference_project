from setuptools import setup, find_packages

with open("requirements.txt") as f:
    install_requires = f.read().strip().split("\n")

setup(
    name="conference_project",
    version="0.0.1",
    description="A platform for students worldwide to discover conferences, fellowships, grants and funded opportunities",
    author="ConferenceHub",
    author_email="contact@conferencehub.app",
    packages=find_packages(),
    zip_safe=False,
    include_package_data=True,
    install_requires=install_requires,
)

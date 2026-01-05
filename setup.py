import setuptools

setuptools.setup(
    name="jupyter-ghostty-server",
    packages=["jupyter_ghostty_server"],
    entry_points={
        "jupyter_serverproxy_servers": [
            "ghostty = jupyter_ghostty_server:setup_ghostty"
        ]
    },
    install_requires=["jupyter-server-proxy"],
    package_data={"jupyter_ghostty_server": ["icons/*"]},
)

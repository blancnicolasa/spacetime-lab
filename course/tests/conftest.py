def pytest_addoption(parser):
    parser.addoption(
        "--update-references",
        action="store_true",
        help="Overwrite the reference frames in tests/references with freshly rendered ones.",
    )

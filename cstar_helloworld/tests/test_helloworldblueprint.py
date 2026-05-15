from cstar_helloworld.app import HelloWorldBlueprint


def test_bp_init() -> None:
    bp = HelloWorldBlueprint(
        name="demo",
        description="hello world demo",
        target="@ankona",
    )
    assert bp.name == "demo"
    assert bp.description == "hello world demo"
    assert bp.target == "@ankona"

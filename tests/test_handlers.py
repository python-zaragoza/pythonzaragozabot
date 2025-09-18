from pythonzaragozabot import handlers


class TestGreetingsHandler:
    def test_it_creates_the_correct_greetings_message(self) -> None:
        template = "Greetings $user! Welcome!"
        greetings = handlers.greetings_message("MadeUpUser", template)

        assert greetings == "Greetings MadeUpUser! Welcome!"

    def test_it_returns_none_if_template_is_wrong(self) -> None:
        greetings = handlers.greetings_message("", "Wrong template $invalid")

        assert greetings is None

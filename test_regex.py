from Regex import RegexFSM


def run_tests():
    regex = RegexFSM("a*4.+hi")

    assert regex.check_string("aaaaaa4uhi") is True
    assert regex.check_string("4uhi") is True
    assert regex.check_string("meow") is False
    assert regex.check_string("4hi") is False
    assert regex.check_string("aaa4xyzhi") is True

    regex = RegexFSM("a+")

    assert regex.check_string("") is False
    assert regex.check_string("a") is True
    assert regex.check_string("aaaa") is True
    assert regex.check_string("b") is False

    regex = RegexFSM("a*")

    assert regex.check_string("") is True
    assert regex.check_string("a") is True
    assert regex.check_string("aaaa") is True
    assert regex.check_string("b") is False

    regex = RegexFSM("a.4")

    assert regex.check_string("ab4") is True
    assert regex.check_string("aX4") is True
    assert regex.check_string("a44") is True
    assert regex.check_string("a4") is False
    assert regex.check_string("abb4") is False

    regex = RegexFSM("abc")

    assert regex.check_string("abc") is True
    assert regex.check_string("ab") is False
    assert regex.check_string("abcd") is False
    assert regex.check_string("axc") is False

    regex = RegexFSM("a+b")

    assert regex.check_string("ab") is True
    assert regex.check_string("aab") is True
    assert regex.check_string("aaaaab") is True
    assert regex.check_string("b") is False
    assert regex.check_string("aa") is False

    regex = RegexFSM("1*2+3")

    assert regex.check_string("23") is True
    assert regex.check_string("123") is True
    assert regex.check_string("111223") is True
    assert regex.check_string("1113") is False
    assert regex.check_string("111222") is False

    print("All tests passed!")

if __name__ == "__main__":
    run_tests()

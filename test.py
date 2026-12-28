from src.fake_model import FakeChatModel

answer = FakeChatModel().invoke("Is this transaction fraudulent?")
print(answer.content)
assert answer.content == "fake response"

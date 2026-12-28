from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.messages import AIMessage, BaseMessage
from langchain_core.outputs import ChatGeneration, ChatResult


class FakeChatModel(BaseChatModel):
    @property
    def _llm_type(self) -> str:
        return "fake_chat_model"

    def _generate(
        self, messages: list[BaseMessage], stop=None, run_manager=None, **kwargs
    ) -> ChatResult:
        """
        Generate a response based on the input prompt.
        """
        msg = AIMessage(content="fake response")
        return ChatResult(generations=[ChatGeneration(message=msg)])

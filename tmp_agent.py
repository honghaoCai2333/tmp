import json
import random
import time


class Agent:
    def __init__(self):
        self.history = []
        self.max_histroy_turns = 3;

        self.doc = {}


    def update_history(self, role, content):
        self.history.append({"role":role, "content":content})

        if len(self.history) > self.max_histroy_turns:
            self.history = self.history[-self.max_histroy_turns:]

    def search_tool(self, query):
        result = []
        for key, content in self.doc.items():
            if key.lower() in query.lower():
                result.append(content)

        if result:
            return "".join(result)

        return "None"

    def llm_decision(self, input):

        # 使用llm client 输入input，判断当前input是否需要调用search tool
        # output format:
        # 如果没有找到对应的内容则仅仅返回None
        pass

    def llm_response_gen(self, user_input, search_content = None):
        response = ""

        if search_content and "None" not in search_content:
            response = search_content
        else :
            if self.history:
                last_topic = self.history[-2]['content']
                # 使用llm根据last topic生成对应的回答并且赋值给response

        return response

    def chat(self, user_input):
        need_search = self.llm_decision(user_input)

        search_result = None
        if need_search:
            search_result = self.search_tool(need_search)

        response = self.llm_response_gen(user_input, search_result)

        self.update_history("user", user_input)
        self.update_history("assistant", response)

        return response

class Memory:
    def __init__(self, storage_file):
        self.memories = self._load_memory()
        self.storage_file = storage_file
    def _load_memory(self):
        # 通过本地storage_file获取对应的memory
        return []

    def save_memory(self):
        with open(self.storage_file, "w") as f:
            json.dump(self.memories, f)

    def add_memory(self, content):
        memory_item = {
            "id": random.randint(0, len(self.memories) - 1),
            "content" : content,
            "create_at" : time.time()
        }
        self.memories.append(memory_item)
        self.save_memory()

    def delete_memory(self, memory_id):
        init_len = len(self.memories)
        self.memories = [m for m in self.memories if m['id'] != memory_id]
        if len(self.memories) < init_len:
            self.save_memory()
            return True
        return False
    def retrieve(self, query):
        if not self.memories:
            return []

        res_memory = []
        for mem in self.memories:
            content_words = mem['content']
            if content_words != "":
                res_memory.append(content_words)

        return res_memory















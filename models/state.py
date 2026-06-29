class AgentState:

    def __init__(self, user_request, file_path):

        self.user_request = user_request

        self.file_path = file_path

        self.dataframe = None

        self.analysis = None

        self.advice = None

        self.report = None

        self.current_step = None

        self.history = []

        self.errors = []
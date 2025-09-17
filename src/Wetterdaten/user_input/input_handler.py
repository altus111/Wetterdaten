
class userInput:
    def __init__(self, pfad: str = "./", file_name: str = "wetterlogger.log", ort: str = "Balgach", language: str = "de", units: str = "metric",
                 polling_time: int = 5, mode: str = "a", delimiter: str = ";", max_entries: int = 1000):
        self._file_path = pfad
        self._file_name = file_name
        self._delimiter = delimiter
        self._max_entries = max_entries
        self._ort = ort
        self._language = language
        self._units = units
        self._polling_time = polling_time
        self._mode = mode

    def __str__(self):
        return f"""
            Logfile      : {self.file_name}
            Pfad         : {self.file_path}
            Ort          : {self.ort}
            Sprache      : {self.language}
            Units        : {self.units}
            Polling-Time : {self.polling_time} sek
            Mode         : {self.mode}
            Delimiter    : {self.delimiter}
            Max-Einträge : {self.max_entries}
        """

    @property
    def ort(self):
        return self._ort

    @ort.setter
    def ort(self, value):
        self._ort = value

    @property
    def language(self):
        return self._language

    @language.setter
    def language(self, value):
        self._language = value

    @property
    def units(self):
        return self._units

    @units.setter
    def units(self, value):
        self._units = value

    @property
    def polling_time(self):
        return self._polling_time

    @polling_time.setter
    def polling_time(self, value):
        self._polling_time = value

    @property
    def mode(self):
        return self._mode

    @mode.setter
    def mode(self, value):
        self._mode = value

    @property
    def file_path(self):
        return self._file_path

    @file_path.setter
    def file_path(self, value):
        self._file_path = value

    @property
    def file_name(self):
        return self._file_name

    @file_name.setter
    def file_name(self, value):
        self._file_name = value

    @property
    def delimiter(self):
        return self._delimiter

    @delimiter.setter
    def delimiter(self, value):
        self._delimiter = value

    @property
    def max_entries(self):
        return self._max_entries

    @max_entries.setter
    def max_entries(self, value):
        self._max_entries = value

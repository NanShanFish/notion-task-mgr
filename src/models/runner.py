import cmd
from typing import IO
from models.datasource import DataSource
from parse_config import CONFIG, Config
class RunnerSharedData:
    def __init__(self, cfg: Config) -> None:
        self.datasources: list[DataSource] = [ DataSource(s) for s in cfg.ds_list]

class BaseRunner(cmd.Cmd):
    def __init__(self, completekey: str = "tab", stdin: IO[str] | None = None, stdout: IO[str] | None = None) -> None:
        super().__init__(completekey, stdin, stdout)

    def do_quit(self, line: str):
        print("bye!")
        return True

class Runner(BaseRunner):
    prompt: str = "mgr% "

    def __init__(self, cfg: Config) -> None:
        super().__init__("tab", None, None)
        self.shared_data: RunnerSharedData = RunnerSharedData(cfg)

    def do_cdds(self, line: str):
        if not line:
            self.do_ls('ds')
        num = -1
        if line.isdigit():
            num = int(line)
        else:
            for idx,ds in enumerate(self.shared_data.datasources):
                if ds.data_source_id == line:
                    num = idx
                elif ds.title == line:
                    num = idx
        if 0 > num or num > len(self.shared_data.datasources):
            print("index error")
            return
        print("change to DataSource", self.shared_data.datasources[num].title)
        _ = DSRunner(self.shared_data, num).cmdloop()
        
    def do_ls(self, line: str):
        if line == 'ds':
            print("DataSources:")
            for (idx, ds) in enumerate(self.shared_data.datasources):
                print(f"\t{idx}: {ds.title} {ds.data_source_id}")
            print()

    def do_pwd(self, line: str):
        self.do_ls("ds")


class DSRunner(BaseRunner):
    prompt: str = "mgr/ds% "

    def __init__(self, shared_data: RunnerSharedData, idx: int) -> None:
        super().__init__("tab", None, None)
        self.shared_data: RunnerSharedData = shared_data
        self.ds: DataSource = shared_data.datasources[idx]

    def do_clear(self, line: str):
        self.shared_data.datasources = []
        
    def do_pwd(self, line: str):
        print(f"{self.ds.title} {self.ds.data_source_id}")

    def do_addpage(self, line: str):
        lst: list[str] = []
        try:
            for i in self.ds.properties.keys():
                tmp = input(f"{i}: ")
                lst.append(tmp)
            self.ds.add_page(lst)
            print("Add page successful")
        except Exception as e:
            print(e)
            print("Add page failed")

    def do_addpages(self, line: str):
        end_flag = input()
        try:
            while(True):
                input_str = input()
                if input_str == end_flag:
                    return
                arg_lst = input_str.split(r'||')
                self.ds.add_page(arg_lst)
        except Exception as e:
            print(e)

    def do_ls(self, line: str):
        print(self.ds.get_properties())

    # TODO: add query func
    # def do_ll(self, line: str):

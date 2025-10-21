import os
import tomllib
from typing import Any

from exception import ConfigException
from utils import quit_with

class Config:
    def __init__(self, cfg: dict[str, Any]):
        mgr: dict[str, str] = cfg['mgr']
        self.token: str = mgr['token']
        self.retry_attempts: int = int(mgr['retry_attempts'])
        self.notion_version: str = mgr['notion_version']
        url: dict[str, str] = cfg['url']
        self.create_page_url: str = url['create_page']
        self.data_source_url: str = url['data_source']

        self.header: dict[str, str] = {
            "Authorization": self.token,
            "Content-Type": "application/json",
            "Notion-Version": self.notion_version,
        }

        datasource_lst = mgr.get("datasources")
        if datasource_lst:
            if isinstance(datasource_lst, str):
                self.ds_list = [datasource_lst]
            elif isinstance(datasource_lst, list) and (len(datasource_lst) ==0 or isinstance(datasource_lst[0], str)):
                self.ds_list = datasource_lst
        else:
            self.ds_list = []



def load_config(path: str):
    if not os.path.exists(path):
        quit_with(f"{path} not exists")
    with open(path, mode="rb") as f:
        config: dict[str, dict[str, Any]] = tomllib.load(f)

    return config

def extend_dict(default_config: dict[str, Any], user_config: dict[str, Any]):
    result = user_config.copy()  # 优先保留用户配置
    for key, default_value in default_config.items():
        if key not in result:
            result[key] = default_value
        else:
            user_value = result[key]
            if isinstance(default_value, dict) and isinstance(user_value, dict):
                result[key] = extend_dict(default_value, user_value)
    return result

def get_config():
    notion_base_url = "https://api.notion.com/v1"
    default_config = {
        "url": {
            "create_page": f"{notion_base_url}/pages",
            "data_source": f"{notion_base_url}/data_sources"
        },
        "mgr": {
            "token": "",
            "retry_attempts": 3,
            "notion_version": "2025-09-03",
        }
    }
    user_config = load_config('./config.toml')
    user_config =  extend_dict(default_config, user_config)

    return Config(user_config)

CONFIG = get_config()


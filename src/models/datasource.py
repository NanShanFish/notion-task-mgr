import json
import requests
from typing import Any
from models.page import NotionPage
from parse_config import CONFIG
from utils import parse_date_time, toISO8601
class DataSource:
    def __init__(self, datasource_id: str) -> None:
        self.properties: dict[str, tuple[str, str]] = {}
        self.max_retries: int = CONFIG.retry_attempts
        self.data_source_id: str = datasource_id
        last_exception = None
        for _ in range(self.max_retries + 1):
            try:
                ret = requests.get(f"{CONFIG.data_source_url}/{datasource_id}", headers=CONFIG.header)
                content: dict[str, Any] = ret.json()
                self.title: str = content['title'][0]['text']['content']
                properties: dict[str, dict[str, str]]|None = content.get('properties')
                if properties:
                    for key, value in properties.items():
                        self.properties[key] = (value['id'], value['type'])
                break
            except requests.Timeout as e:
                last_exception = e
            except requests.ConnectionError as e:
                last_exception = e
            except requests.RequestException as e:
                last_exception = e
            except Exception as e:
                raise e
        if last_exception:
            raise last_exception

    def get_properties(self):
        return list(self.properties.keys())

    def add_page(self, values: list[str]):
        creator = NotionPage("data_source_id", self.data_source_id)
        lst = self.get_properties()
        if len(values) != len(lst):
            raise Exception("create page failed, no enough args")
        for idx,key in enumerate(lst):
            _, t = self.properties[key]
            if t == 'select':
                creator = creator.add_select(key, values[idx])
            elif t == 'tickbox':
                creator = creator.add_tickbox(key, bool(values[idx]))
            elif t == 'text':
                creator = creator.add_text(key, values[idx])
            elif t == 'date':
                creator = creator.add_date(key, toISO8601(parse_date_time(values[idx])))
            elif t == 'title':
                creator = creator.add_title(key, values[idx])
        last_exception = None
        for _ in range(self.max_retries + 1):
            try:
                ret = requests.post(f"{CONFIG.create_page_url}",
                                    headers=CONFIG.header,
                                    json=creator.build())
                break
            except requests.Timeout as e:
                last_exception = e
            except requests.ConnectionError as e:
                last_exception = e
            except requests.RequestException as e:
                last_exception = e
            except Exception as e:
                raise e
        if last_exception:
            raise last_exception

    # TODO: add get_pages func
    # def get_pages(self, filter: dict[str, Any]|None = None, filter_fileds: list[str]|None = None) :

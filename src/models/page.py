from enum import Enum, auto
from typing import Any, Optional
import json

# TODO: Add class from dict load page.
# class PageFromDict:

class NotionPageProperty:
    """Notion 属性基类"""

    @classmethod
    def create_title(cls, content: str):
        """创建标题属性"""
        return {
            "title": [
                {
                    "type": "text",
                    "text": {"content": content }
                }
            ]
        }

    @classmethod
    def create_select(cls, name: str):
        """创建选择属性"""
        return {"select": {"name": name}}

    @classmethod
    def create_date(cls, start: str, end: Optional[str] = None):
        """创建日期属性"""
        date_obj = {"start": start}
        if end:
            date_obj["end"] = end
        return {"date": date_obj}

    @classmethod
    def create_tickbox(cls, value: bool):
        """创建复选框属性"""
        return {"checkbox": value}

    @classmethod
    def create_text(cls, value: str):
        return {
                "type": "rich_text",
                "rich_text": [
                    {
                        "type": "text",
                        "text": { "content": value }
                    }
                ]
            }

class PageParent(Enum):
    DataSource = auto()
    DataBase = auto()


class NotionPage:
    """Notion 页面"""

    def __init__(self, parent_key: str, parent_id: str):
        self.parent_key: str = parent_key
        self.parent_id: str = parent_id
        self.properties: dict[str,Any] = {}

    def add_title(self, property_name: str, content: str):
        """添加标题属性"""
        self.properties[property_name] = NotionPageProperty.create_title(content)
        return self

    def add_select(self, property_name: str, option_name: str):
        """添加选择属性"""
        self.properties[property_name] = NotionPageProperty.create_select(option_name)
        return self

    def add_date(self, property_name: str, start_date: str, end_date: str|None = None):
        """添加日期属性"""
        self.properties[property_name] = NotionPageProperty.create_date(start_date, end_date)
        return self

    def add_tickbox(self, property_name: str, value: bool):
        """添加复选框属性"""
        self.properties[property_name] = NotionPageProperty.create_tickbox(value)
        return self

    def add_text(self, property_name: str, value: str):
        self.properties[property_name] = NotionPageProperty.create_text(value)
        return self

    def build(self) -> dict[str, Any]:
        """构建完整的 Notion API 数据结构"""
        return {
            "parent": {
                self.parent_key : self.parent_id
            },
            "properties": self.properties
        }

    def to_json(self, indent: int = 2):
        """转换为 JSON 字符串"""
        data = self.build()
        return json.dumps(data, ensure_ascii=False, indent=indent)

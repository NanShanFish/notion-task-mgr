from typing import NewType, Any, List, Dict

# 更精确的类型定义
FilterCondition = NewType('FilterCondition', Dict[str, Any])
SortCondition = NewType('SortCondition', List[Dict[str, Any]])

class FilterGen:
    @classmethod
    def and_(cls, conditions: List[FilterCondition]) -> FilterCondition:
        """创建 AND 逻辑条件"""
        return FilterCondition({"and": conditions})
    
    @classmethod
    def or_(cls, conditions: List[FilterCondition]) -> FilterCondition:
        """创建 OR 逻辑条件"""
        return FilterCondition({"or": conditions})
    
    @classmethod
    def contains(cls, property: str, tar_str: str) -> FilterCondition:
        """创建文本包含条件"""
        return FilterCondition({
            "property": property,
            "rich_text": {
                "contains": tar_str
            }
        })
    
    @classmethod
    def checkbox_equal(cls, property: str, eq: bool) -> FilterCondition:
        """创建复选框相等条件"""
        return FilterCondition({
            "property": property,
            "checkbox": {
                "equals": eq
            }
        })
    
    @classmethod
    def gen_sort(cls, sort_list: List[tuple[str, bool]]) -> SortCondition:
        """生成排序条件"""
        return SortCondition([
            {
                "property": property, 
                "direction": "ascending" if ascending else "descending"
            }
            for property, ascending in sort_list
        ])
    
    @classmethod
    def gen_query(cls, filter_condition: FilterCondition, sort_condition: SortCondition) -> Dict[str, Any]:
        """生成完整的查询体"""
        return {
            "filter": filter_condition,
            "sorts": sort_condition
        }

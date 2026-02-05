# 活动建议模块

class ActivitySuggestions:
    """提供活动建议的类"""
    
    def __init__(self):
        # 活动建议列表
        self.suggestions = [
            "站起来伸展一下身体",
            "喝一杯水，保持水分",
            "在办公室里走动几分钟",
            "做几个深呼吸放松一下",
            "转动一下脖子和肩膀",
            "眺望远处，缓解眼疲劳",
            "做几个深蹲，活动下肢",
            "伸展一下手臂和手腕",
            "去窗边看看外面的风景",
            "做几个简单的瑜伽动作"
        ]
        self.current_index = 0
    
    def get_random_suggestion(self):
        """获取随机活动建议"""
        import random
        return random.choice(self.suggestions)
    
    def get_next_suggestion(self):
        """获取下一个活动建议（循环）"""
        suggestion = self.suggestions[self.current_index]
        self.current_index = (self.current_index + 1) % len(self.suggestions)
        return suggestion
    
    def add_suggestion(self, suggestion):
        """添加新的活动建议"""
        if suggestion and suggestion not in self.suggestions:
            self.suggestions.append(suggestion)
    
    def remove_suggestion(self, suggestion):
        """移除活动建议"""
        if suggestion in self.suggestions:
            self.suggestions.remove(suggestion)
    
    def get_all_suggestions(self):
        """获取所有活动建议"""
        return self.suggestions.copy()
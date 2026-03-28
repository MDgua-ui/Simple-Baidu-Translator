# 极简百度AI文本翻译器
from aip import AipNlp
from config import BAIDU_APP_ID, BAIDU_API_KEY, BAIDU_SECRET_KEY

# 初始化翻译客户端
client = AipNlp(BAIDU_APP_ID, BAIDU_API_KEY, BAIDU_SECRET_KEY)

def translate_text(text, from_lang="zh", to_lang="en"):
    """调用百度AI文本翻译接口"""
    try:
        result = client.translate(text, from_lang, to_lang)
        return result["trans_result"][0]["dst"]
    except Exception as e:
        return f"翻译失败：{str(e)}"

if __name__ == "__main__":
    print("🎉 极简百度AI文本翻译器")
    print("="*40)
    print("请选择翻译方向：")
    print("1. 中文 → 英文")
    print("2. 英文 → 中文")
    choice = input("输入选项（1/2）：")
    
    # 设置翻译方向
    from_lang, to_lang = "zh", "en"
    if choice == "2":
        from_lang, to_lang = "en", "zh"
    
    # 输入待翻译文本
    text = input("请输入要翻译的文本：")
    result = translate_text(text, from_lang, to_lang)
    
    # 输出结果
    print("\n📝 翻译结果：")
    print(result)
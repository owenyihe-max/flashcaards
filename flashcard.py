import random as r

common_words = [
    {'english': "the", 'chinese': "的"},
    {'english': "be", 'chinese': "是"},
    {'english': "to", 'chinese': "到"},
    {'english': "of", 'chinese': "的"},
    {'english': "and", 'chinese': "和"},
    {'english': "a", 'chinese': "一"},
    {'english': "in", 'chinese': "在"},
    {'english': "that", 'chinese': "那"},
    {'english': "have", 'chinese': "有"},
    {'english': "I", 'chinese': "我"},
    {'english': "it", 'chinese': "它"},
    {'english': "for", 'chinese': "为"},
    {'english': "not", 'chinese': "不"},
    {'english': "on", 'chinese': "在"},
    {'english': "with", 'chinese': "与"},
    {'english': "he", 'chinese': "他"},
    {'english': "as", 'chinese': "如"},
    {'english': "you", 'chinese': "你"},
    {'english': "do", 'chinese': "做"},
    {'english': "at", 'chinese': "在"},
    {'english': "this", 'chinese': "这"},
    {'english': "but", 'chinese': "但"},
    {'english': "his", 'chinese': "他的"},
    {'english': "by", 'chinese': "通过"},
    {'english': "from", 'chinese': "从"},
    {'english': "they", 'chinese': "他们"},
    {'english': "we", 'chinese': "我们"},
    {'english': "say", 'chinese': "说"},
    {'english': "her", 'chinese': "她的"},
    {'english': "she", 'chinese': "她"},
    {'english': "or", 'chinese': "或"},
    {'english': "an", 'chinese': "一"},
    {'english': "will", 'chinese': "将"},
    {'english': "my", 'chinese': "我的"},
    {'english': "one", 'chinese': "一"},
    {'english': "all", 'chinese': "所有"},
    {'english': "would", 'chinese': "会"},
    {'english': "there", 'chinese': "那里"},
    {'english': "their", 'chinese': "他们的"},
    {'english': "what", 'chinese': "什么"},
    {'english': "so", 'chinese': "所以"},
    {'english': "up", 'chinese': "向上"},
    {'english': "out", 'chinese': "出去"},
    {'english': "if", 'chinese': "如果"},
    {'english': "about", 'chinese': "关于"},
    {'english': "who", 'chinese': "谁"},
    {'english': "get", 'chinese': "得到"},
    {'english': "which", 'chinese': "哪个"},
    {'english': "go", 'chinese': "去"},
    {'english': "me", 'chinese': "我"},
    {'english': "when", 'chinese': "当"},
    {'english': "make", 'chinese': "做"},
    {'english': "can", 'chinese': "可以"},
    {'english': "like", 'chinese': "喜欢"},
    {'english': "time", 'chinese': "时间"},
    {'english': "no", 'chinese': "不"},
    {'english': "just", 'chinese': "只是"},
    {'english': "him", 'chinese': "他"},
    {'english': "know", 'chinese': "知道"},
    {'english': "take", 'chinese': "拿"},
    {'english': "people", 'chinese': "人们"},
    {'english': "into", 'chinese': "进入"},
    {'english': "year", 'chinese': "年"},
    {'english': "your", 'chinese': "你的"},
    {'english': "good", 'chinese': "好"},
    {'english': "some", 'chinese': "一些"},
    {'english': "could", 'chinese': "可以"},
    {'english': "them", 'chinese': "他们"},
    {'english': "see", 'chinese': "看见"},
    {'english': "other", 'chinese': "其他"},
    {'english': "than", 'chinese': "比"},
    {'english': "then", 'chinese': "然后"},
    {'english': "now", 'chinese': "现在"},
    {'english': "look", 'chinese': "看"},
    {'english': "only", 'chinese': "只有"},
    {'english': "come", 'chinese': "来"},
    {'english': "its", 'chinese': "它的"},
    {'english': "over", 'chinese': "之上"},
    {'english': "think", 'chinese': "想"},
    {'english': "also", 'chinese': "也"},
    {'english': "back", 'chinese': "回来"},
    {'english': "after", 'chinese': "之后"},
    {'english': "use", 'chinese': "使用"},
    {'english': "two", 'chinese': "二"},
    {'english': "how", 'chinese': "怎么"},
    {'english': "our", 'chinese': "我们的"},
    {'english': "work", 'chinese': "工作"},
    {'english': "first", 'chinese': "第一"},
    {'english': "well", 'chinese': "好"},
    {'english': "way", 'chinese': "方式"},
    {'english': "even", 'chinese': "甚至"},
    {'english': "new", 'chinese': "新的"},
    {'english': "want", 'chinese': "想要"},
    {'english': "because", 'chinese': "因为"},
    {'english': "any", 'chinese': "任何"},
    {'english': "these", 'chinese': "这些"},
    {'english': "give", 'chinese': "给"},
    {'english': "day", 'chinese': "天"},
    {'english': "most", 'chinese': "最"},
    {'english': "us", 'chinese': "我们"}
]
def quiz(words):
    r.shuffle(words)
    score=0
    amount=0
    for word in words:
        print(f'{word['english']} 的中文是什么？')
        user=input('你的答案：').strip().lower()
        answer=word['chinese'].lower().strip()

        if user == answer:
            score+=1
            amount+=1
            print(f'对。你做了 {amount}/{len(common_words)} 道题。')
            
        else:
            amount+=1
            print('不对。'+f'答案是 {word['chinese']}。你做了 {amount}/{len(common_words)} 道题。\n')
    
    print(f'你完成了考试！你的得分是：{score}/{len(common_words)}')
        

def main():
    print('欢迎使用这款语言学习应用程序!')
    input('按回车键开始测验。')
    quiz(common_words)

if __name__ =="__main__":
    main()



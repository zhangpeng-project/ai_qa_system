knowledge_base = {
    "什么是人工智能？": "人工智能（Artificial Intelligence，简称AI）是计算机科学的一个分支，致力于研究、开发用于模拟、延伸和扩展人的智能的理论、方法、技术及应用系统。人工智能领域的研究包括机器人、语言识别、图像识别、自然语言处理和专家系统等。",
    "Python在人工智能中的作用？": "Python是人工智能领域最常用的编程语言，主要因为：1）拥有丰富的AI库（如TensorFlow、PyTorch、Scikit-learn）；2）语法简洁易读，适合快速原型开发；3）强大的数据处理能力（NumPy、Pandas）；4）活跃的社区支持和丰富的资源。",
    "机器学习和深度学习的区别？": "机器学习是人工智能的子集，通过算法让计算机从数据中学习规律；深度学习是机器学习的子集，使用多层神经网络模拟人脑进行特征学习。简单说，深度学习需要大量数据和计算资源，能自动提取特征；传统机器学习需要人工提取特征，数据需求较少。",
    "什么是机器学习？": "机器学习是人工智能的核心技术之一，它使计算机系统能够通过数据和经验自动改进性能，而无需进行明确编程。机器学习算法使用统计技术，让计算机能够从数据中学习并做出预测或决策。",
    "什么是深度学习？": "深度学习是机器学习的一个分支，使用多层人工神经网络来模拟人脑的学习过程。它能够自动从原始数据中提取特征，在图像识别、语音识别、自然语言处理等领域取得了突破性进展。",
    "人工智能的应用领域有哪些？": "人工智能的应用领域非常广泛，包括：1）计算机视觉（图像识别、人脸识别）；2）自然语言处理（语音助手、机器翻译）；3）推荐系统（电商推荐、内容推荐）；4）自动驾驶；5）医疗诊断；6）金融风控；7）智能客服等。",
    "什么是神经网络？": "神经网络是模拟人脑神经元结构的计算模型，由大量相互连接的节点（神经元）组成。每个神经元接收输入，通过激活函数处理后传递给下一层神经元。深度学习就是基于多层神经网络的机器学习技术。",
    "什么是监督学习？": "监督学习是机器学习的一种范式，使用标注好的数据进行训练。训练数据包含输入特征和对应的标签，模型学习从输入到输出的映射关系。常见应用包括分类（如垃圾邮件识别）和回归（如房价预测）。",
    "什么是非监督学习？": "非监督学习是机器学习的一种范式，使用未标注的数据进行训练。模型从数据中自动发现模式和结构，无需人工标注。常见应用包括聚类（如客户分群）和降维（如数据可视化）。",
    "什么是强化学习？": "强化学习是机器学习的一种范式，智能体通过与环境交互，根据获得的奖励或惩罚来学习最优策略。智能体在每一步选择动作，环境返回奖励信号，目标是最大化长期累积奖励。常见应用包括游戏AI、机器人控制等。",
    "什么是自然语言处理？": "自然语言处理（NLP）是人工智能的一个分支，研究如何让计算机理解、处理和生成人类语言。NLP技术包括语音识别、机器翻译、文本分类、情感分析、问答系统等，广泛应用于智能助手、搜索引擎、社交媒体分析等领域。",
    "什么是计算机视觉？": "计算机视觉是人工智能的一个分支，研究如何让计算机看懂图像和视频。主要技术包括图像识别、目标检测、图像分割、人脸识别、图像生成等，应用于安防监控、自动驾驶、医疗影像分析等领域。",
    "人工智能的发展历史？": "人工智能的发展可分为三个阶段：1）1956-1974年：起步期，达特茅斯会议提出AI概念；2）1980-1993年：发展期，专家系统和机器学习兴起；3）2012年至今：爆发期，深度学习和大数据推动AI快速发展，AlphaGo、GPT等标志性成果涌现。",
    "什么是GPT？": "GPT（Generative Pre-trained Transformer）是OpenAI开发的大型语言模型，基于Transformer架构。它通过预训练学习海量文本数据，能够生成连贯的自然语言文本，支持对话、写作、翻译等多种任务。GPT系列包括GPT-1、GPT-2、GPT-3、GPT-4等版本。",
    "什么是TensorFlow？": "TensorFlow是Google开发的开源机器学习框架，用于构建和训练深度学习模型。它提供了丰富的工具和库，支持CPU和GPU加速，适用于图像识别、自然语言处理、语音识别等多种AI应用。",
    "什么是PyTorch？": "PyTorch是Facebook开发的开源机器学习框架，以动态计算图和Pythonic设计著称。它提供了灵活的接口和强大的GPU加速能力，深受研究人员喜爱，广泛应用于学术研究和工业界。",
    "什么是过拟合？": "过拟合是机器学习中的常见问题，模型在训练数据上表现很好，但在新数据上表现较差。这是因为模型过于复杂，记住了训练数据中的噪声而不是真正的规律。解决方法包括增加数据量、正则化、简化模型结构等。",
    "什么是欠拟合？": "欠拟合是机器学习中的问题，模型在训练数据和测试数据上表现都很差。这是因为模型过于简单，无法捕捉数据中的复杂规律。解决方法包括增加模型复杂度、特征工程、调整超参数等。",
    "什么是特征工程？": "特征工程是机器学习中非常重要的步骤，指从原始数据中提取和构造有效的特征。好的特征能够显著提升模型性能。特征工程包括特征选择、特征转换、特征构造等，需要领域知识和经验。",
    "人工智能的未来发展趋势？": "人工智能的未来发展趋势包括：1）大语言模型持续进化；2）多模态AI（融合文本、图像、语音）；3）AI与机器人结合；4）边缘AI（在设备端运行）；5）AI伦理和安全；6）AI辅助科学研究等。"
}

keyword_categories = {
    "基础概念": ["人工智能", "机器学习", "深度学习", "神经网络", "AI"],
    "学习方法": ["监督学习", "非监督学习", "强化学习", "过拟合", "欠拟合", "特征工程"],
    "技术领域": ["自然语言处理", "NLP", "计算机视觉", "推荐系统"],
    "工具框架": ["Python", "TensorFlow", "PyTorch", "GPT", "Scikit-learn"],
    "应用与发展": ["应用领域", "发展历史", "未来趋势"]
}

stop_words = {'的', '是', '在', '和', '有', '什么', '什么是', '？', '吗', '了', '我', '你', '他', '她', '它', '我们', '你们', '他们', '这个', '那个', '这些', '那些', '可以', '能', '会', '不', '也', '都', '就', '还', '要', '着', '过', '呢', '吧', '啊', '哦', '嗯', '哈'}

all_keywords = set()
for category in keyword_categories.values():
    for kw in category:
        all_keywords.add(kw)

user_queries = []


def extract_keywords(text):
    text = text.replace('？', '').replace('?', '').replace('。', '').replace('，', '').replace(',', '').replace('！', '').replace('!', '')
    words = text.split()
    keywords = set()
    for word in words:
        if len(word) >= 2 and word not in stop_words:
            keywords.add(word)
    for category, kws in keyword_categories.items():
        for kw in kws:
            if kw in text:
                keywords.add(kw)
    return keywords


def find_best_match(user_question):
    user_keywords = extract_keywords(user_question)
    best_match = None
    max_intersection = 0

    for question, answer in knowledge_base.items():
        question_keywords = extract_keywords(question)
        intersection = len(user_keywords & question_keywords)
        if intersection > max_intersection:
            max_intersection = intersection
            best_match = (question, answer)

    return best_match if max_intersection >= 1 else None


def display_keywords():
    print("\n" + "=" * 50)
    print("📚 知识库关键词分类")
    print("=" * 50)
    for category, keywords in keyword_categories.items():
        print(f"\n【{category}】")
        print("  " + "、".join(keywords))
    print(f"\n总关键词数：{len(all_keywords)}")
    print("=" * 50)


def main():
    print("╔" + "═" * 48 + "╗")
    print("║       🤖 人工智能基础问答系统       ║")
    print("╚" + "═" * 48 + "╝")
    print("\n欢迎使用！我可以回答您关于人工智能基础的问题。")
    print("输入问题即可提问，输入\"退出\"结束对话。")
    print(f"当前知识库包含 {len(knowledge_base)} 个问题。")
    display_keywords()

    while True:
        print("\n" + "-" * 50)
        user_input = input("请输入您的问题：").strip()

        if not user_input:
            print("❌ 请输入有效问题！")
            continue

        user_queries.append(user_input)

        if user_input == "退出":
            print("🎉 感谢您的使用！再见！")
            print(f"\n本次对话共提问 {len(user_queries)} 次")
            break

        print(f"\n🤔 正在匹配知识库...")
        match = find_best_match(user_input)

        if match:
            question, answer = match
            print("\n✅ 找到匹配答案：")
            print(f"问题：{question}")
            print(f"答案：{answer}")
        else:
            print("\n❌ 抱歉，未找到相关答案，请尝试其他问题。")


if __name__ == "__main__":
    main()
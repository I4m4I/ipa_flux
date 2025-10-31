from datasets import load_dataset
from PIL import Image
# 加载生成的 JSON 文件
dataset = load_dataset("json", data_files="data/dataset.json")

# 查看数据集内容
print(dataset)
print(dataset["train"][0])  # 访问第一条记录

raw_image = Image.open(dataset['train']['image'][0]).convert("RGB")
#raw_image.show()
print(f"Image size: {raw_image.size}")
print(f"Image mode: {raw_image.mode}")
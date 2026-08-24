import torch 
import torch.nn as nn
from torchvision.models import resnet50, ResNet50_Weights
from PIL import Image 
import os

cat_folder = "data/archive/PetImages/Cat"
cat_files = os.listdir(cat_folder)


weights = ResNet50_Weights.DEFAULT
preprocess = weights.transforms()

model = resnet50(weights=weights)

model.fc = nn.Identity()

stack = []
for filename in cat_files[:5]:
    image_path = os.path.join(cat_folder, filename)
    image = Image.open(image_path)
    image_tensor = preprocess(image)
    stack.append(image_tensor)
    print(filename, image_tensor.shape)
stacked = torch.stack(stack)
print(stacked.size())

model.eval()
with  torch.no_grad():
    features = model(stacked)
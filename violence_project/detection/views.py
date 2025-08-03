from django.shortcuts import render
from transformers import AutoImageProcessor, AutoModelForImageClassification
from PIL import Image
from rest_framework.decorators import api_view, parser_classes
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser
import torch

model_name = "jaranohaal/vit-base-violence-detection"
processor = AutoImageProcessor.from_pretrained(model_name)
model = AutoModelForImageClassification.from_pretrained(model_name)

@api_view(['POST'])
@parser_classes([MultiPartParser])
def detect_violence(request):
    image_file = request.FILES.get('file')
    if not image_file:
        return Response({'error': "File not found/file not provided"}, status = 400)
    image = Image.open(image_file)
    inputs = processor(images=image, return_tensors="pt")
    with torch.no_grad():
        outputs = model(**inputs)

    logits = outputs.logits
    predicted_label_id = logits.argmax(-1).item()
    labels = model.config.id2label
    label = labels[predicted_label_id]
    return Response({'label': label})
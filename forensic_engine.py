import torch
import open_clip as clip
from PIL import Image
import os


class ForensicEngine:

    def __init__(self):

        # Device setup
        self.device = "cuda" if torch.cuda.is_available() else "cpu"

        # Load OpenCLIP model
        self.model, _, self.preprocess = clip.create_model_and_transforms(
            "ViT-B-32",
            pretrained="openai"
        )

        self.model = self.model.to(self.device)

        # Tokenizer
        self.tokenizer = clip.get_tokenizer("ViT-B-32")

        print(f"Forensic Engine activated on: {self.device}")

    def search_evidence(self, query, image_paths):

        # Encode text
        text_tokens = self.tokenizer([query]).to(self.device)

        with torch.no_grad():
            text_features = self.model.encode_text(text_tokens)
            text_features /= text_features.norm(dim=-1, keepdim=True)

        results = []

        for img_path in image_paths:

            try:
                image = Image.open(img_path).convert("RGB")
                image_input = self.preprocess(image).unsqueeze(0).to(self.device)

                with torch.no_grad():
                    image_features = self.model.encode_image(image_input)
                    image_features /= image_features.norm(dim=-1, keepdim=True)

                similarity = (
                    image_features @ text_features.T
                ).item()

                results.append((img_path, similarity))

            except Exception as e:
                print(f"Error processing {img_path}: {e}")

        results.sort(key=lambda x: x[1], reverse=True)

        return results
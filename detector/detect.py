from ultralytics import YOLO
from PIL import Image
import cv2


class IngredientDetector:

    def __init__(self, model_path: str, conf: float = 0.5):
        self.model = YOLO(model_path)
        self.conf = conf

    def detect(self, image_path):

        results = self.model.predict(
            source=image_path,
            conf=self.conf,
            save=False,
            verbose=False
        )

        result = results[0]

        plotted = result.plot()

        plotted = cv2.cvtColor(
            plotted,
            cv2.COLOR_BGR2RGB
        )

        result_image = Image.fromarray(plotted)

        detections = []

        unique = {}

        names = result.names

        for box in result.boxes:

            class_id = int(box.cls.item())

            confidence = float(box.conf.item())

            ingredient = names[class_id]

            if ingredient not in unique:

                unique[ingredient] = confidence

            else:

                unique[ingredient] = max(
                    unique[ingredient],
                    confidence
                )

        for ingredient, confidence in unique.items():

            detections.append({

                "name": ingredient,

                "confidence": round(confidence, 2)

            })

        detections.sort(
            key=lambda x: x["confidence"],
            reverse=True
        )

        return result_image, detections

    def detect_names(self, image_path):

        _, detections = self.detect(image_path)

        return [

            item["name"]

            for item in detections

        ]


if __name__ == "__main__":

    detector = IngredientDetector(
        model_path="models/best.pt",
        conf=0.5
    )

    image = "test_images/test1.jpg"

    result_image, detections = detector.detect(image)

    print("=" * 60)

    print("Detected Ingredients")

    print("=" * 60)

    for item in detections:

        print(

            f"{item['name']:<15}"

            f"{item['confidence']:.2f}"

        )

    print()

    print(detector.detect_names(image))

    # Hiển thị ảnh
    result_image.show()
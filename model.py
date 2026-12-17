<<<<<<< HEAD

import torch
import torch.nn as nn


class DigitCNN(nn.Module):

    def __init__(self):
        super().__init__()

        # Feature extraction layers
        self.features = nn.Sequential(

            # First convolution layer
            nn.Conv2d(1, 32, kernel_size=3, padding=1),

            nn.ReLU(),

            nn.MaxPool2d(2),

            # Second convolution layer
            nn.Conv2d(32, 64, kernel_size=3, padding=1),

            nn.ReLU(),

            nn.MaxPool2d(2)
        )

        # Classification layers
        self.classifier = nn.Sequential(

            nn.Flatten(),

            nn.Linear(64 * 7 * 7, 128),

            nn.ReLU(),

            nn.Dropout(0.25),

            nn.Linear(128, 10)
        )

    def forward(self, x):

        x = self.features(x)

        x = self.classifier(x)

        return x
=======

import torch
import torch.nn as nn


class DigitCNN(nn.Module):

    def __init__(self):
        super().__init__()

        # Feature extraction layers
        self.features = nn.Sequential(

            # First convolution layer
            nn.Conv2d(1, 32, kernel_size=3, padding=1),

            nn.ReLU(),

            nn.MaxPool2d(2),

            # Second convolution layer
            nn.Conv2d(32, 64, kernel_size=3, padding=1),

            nn.ReLU(),

            nn.MaxPool2d(2)
        )

        # Classification layers
        self.classifier = nn.Sequential(

            nn.Flatten(),

            nn.Linear(64 * 7 * 7, 128),

            nn.ReLU(),

            nn.Dropout(0.25),

            nn.Linear(128, 10)
        )

    def forward(self, x):

        x = self.features(x)

        x = self.classifier(x)

        return x
>>>>>>> ea4a908561890aaa7e754a68f5bdf7a3b23462f2

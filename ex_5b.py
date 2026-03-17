import numpy as np
from sklearn import datasets
import torch
import torch.nn as nn
import torch.optim as optim
import torchbnn as bnn
import matplotlib.pyplot as plt

# Load Iris dataset
dataset = datasets.load_iris()
data = dataset.data
target = dataset.target

# Convert dataset to PyTorch tensors
data_tensor = torch.from_numpy(data).float()
target_tensor = torch.from_numpy(target).long()

# Define the Bayesian Neural Network model
model = nn.Sequential(
    bnn.BayesLinear(prior_mu=0, prior_sigma=0.1, in_features=4, out_features=100),
    nn.ReLU(),
    bnn.BayesLinear(prior_mu=0, prior_sigma=0.1, in_features=100, out_features=3)
)

# Define the loss functions
cross_entropy_loss = nn.CrossEntropyLoss()
klloss = bnn.BKLLoss(reduction='mean', last_layer_only=False)

# Define the optimizer
optimizer = optim.Adam(model.parameters(), lr=0.01)

# Training loop
for step in range(3000):

    # Forward pass
    models = model(data_tensor)

    # Calculate Cross Entropy and KL loss
    cross_entropy = cross_entropy_loss(models, target_tensor)
    kl = klloss(model)

    # Total cost
    total_cost = cross_entropy + 0.01 * kl

    # Backward pass
    optimizer.zero_grad()
    total_cost.backward()
    optimizer.step()


# Final prediction and accuracy calculation
models = model(data_tensor)
_, predicted = torch.max(models.data, 1)

correct = (predicted == target_tensor).sum()
accuracy = 100 * float(correct) / target_tensor.size(0)

# Final output
cross_entropy = cross_entropy_loss(models, target_tensor)
kl = klloss(model)

print(f"Final Accuracy: {accuracy:.2f}%")
print(f"Final CE: {cross_entropy.item():.2f}, Final KL: {kl.item():.2f}")


# Function to plot the results
def draw_graph(predicted):

    fig = plt.figure(figsize=(16, 8))

    fig_1 = fig.add_subplot(1, 2, 1)
    fig_2 = fig.add_subplot(1, 2, 2)

    # Plot the true labels
    z1_plot = fig_1.scatter(data[:, 0], data[:, 1], c=target, marker='v')

    # Plot the predicted labels
    z2_plot = fig_2.scatter(data[:, 0], data[:, 1], c=predicted)

    plt.colorbar(z1_plot, ax=fig_1)
    plt.colorbar(z2_plot, ax=fig_2)

    fig_1.set_title("REAL")
    fig_2.set_title("PREDICT")

    plt.show()


# Final predictions and plot
draw_graph(predicted)
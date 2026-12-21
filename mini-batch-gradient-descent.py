import torch
def squared_loss(y_predicted: torch.tensor, y_true: torch.tensor) -> torch.tensor:
    return ((y_predicted - y_true)**2) / 2

def mini_batch_gradient_descent(X: torch.tensor,
                                y: torch.tensor,
                                alpha: float,
                                batch_size: int, 
                                epochs: int):

    
    w = torch.randn((X.shape[1]), requires_grad=True) #weights
    b = torch.randn((1, ), requires_grad=True) #bias

    for epoch in range(epochs):
        total_loss = 0.0 
        number_of_batches = 0
        indices = torch.randperm(len(X))
        for start in range(0, len(X), batch_size):
            batch_indices = indices[start: start + batch_size]

            X_batch = X[batch_indices]
            y_batch = y[batch_indices]

            y_hat = torch.matmul(X_batch, w) + b #predicted values

            loss = squared_loss(y_predicted=y_hat, y_true=y_batch).mean()
            loss.backward()

            with torch.no_grad():
                w -= alpha * w.grad
                b -= alpha * b.grad

                w.grad.zero_()
                b.grad.zero_()

            total_loss += loss.item()
            number_of_batches += 1

        print(f"Epoch {epoch + 1}: Loss -> {total_loss / number_of_batches:.4f}")

    return w, b

            



            


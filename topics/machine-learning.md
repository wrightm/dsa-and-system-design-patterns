# Machine learning

Algorithms written from scratch in plain Java. Building applications on top of large language models (retrieval pipelines, agents, serving) is system design and is not listed here.

## Foundations

- [ ] **Vectors, matrices and the operations models need**
- [ ] **Derivatives, gradients and the chain rule**
- [ ] **Numerical gradient checking** — needs: gradients
- [ ] **Probability, likelihood and Bayes' rule**
- [ ] **Train, validation and test splits, and data leakage**
- [ ] **Cross-validation**
- [ ] **Bias, variance, overfitting and underfitting**
- [ ] **Feature scaling and normalisation**
- [ ] **One-hot and other categorical encodings**
- [ ] **Floating point in ML** (overflow in exp, log-sum-exp, summation error)

## Optimisation

- [ ] **Gradient descent** — needs: gradients
- [ ] **Stochastic and mini-batch gradient descent** — needs: gradient descent
- [ ] **Learning rate, and what too large and too small look like** — needs: gradient descent
- [ ] **Momentum and Nesterov momentum** — needs: gradient descent
- [ ] **RMSProp and Adam** — needs: momentum · wild: PyTorch torch.optim
- [ ] **Learning rate schedules and warm-up**
- [ ] **Newton's method and why second-order methods are rare in deep learning**
- [ ] **Convex and non-convex loss surfaces**

## Supervised learning

- [ ] **Linear regression** (normal equation and gradient descent) — needs: gradient descent
- [ ] **Polynomial regression and overfitting** — needs: linear regression
- [ ] **Ridge and lasso regularisation** — needs: linear regression
- [ ] **Logistic regression** — needs: gradient descent
- [ ] **Softmax regression and cross-entropy** — needs: logistic regression
- [ ] **The perceptron**
- [ ] **k-nearest neighbours** — needs: heap, k-d tree · wild: scikit-learn KNeighborsClassifier
- [ ] **Naive Bayes** — needs: Bayes' rule
- [ ] **Decision trees** (entropy, Gini, choosing a split) — wild: scikit-learn tree
- [ ] **Random forests and bagging** — needs: decision trees
- [ ] **AdaBoost** — needs: decision trees
- [ ] **Gradient boosted trees** — needs: decision trees, gradient descent · wild: XGBoost, LightGBM
- [ ] **Support vector machines and the kernel trick**

## Unsupervised learning

- [ ] **k-means and k-means++** — wild: scikit-learn KMeans
- [ ] **Hierarchical clustering** — needs: union-find
- [ ] **DBSCAN**
- [ ] **Gaussian mixture models and expectation-maximisation** — needs: likelihood
- [ ] **Principal component analysis** — needs: matrices
- [ ] **Singular value decomposition and power iteration** — needs: matrices
- [ ] **t-SNE**
- [ ] **Anomaly detection with isolation forests** — needs: decision trees

## Evaluation

- [ ] **Loss functions** (squared error, cross-entropy, hinge, Huber)
- [ ] **Accuracy, precision, recall and F1**
- [ ] **The confusion matrix**
- [ ] **ROC curves and AUC**
- [ ] **Calibration**
- [ ] **Ranking metrics** (MRR, NDCG)

## Neural networks

- [ ] **A single neuron and activation functions** — needs: logistic regression
- [ ] **The multilayer perceptron and the forward pass** — needs: matrices
- [ ] **Backpropagation** — needs: chain rule
- [ ] **Automatic differentiation** (a small reverse-mode engine) — needs: backpropagation, topological sort · wild: micrograd, PyTorch autograd
- [ ] **Weight initialisation** (Xavier, He)
- [ ] **Vanishing and exploding gradients** — needs: backpropagation
- [ ] **Dropout and weight decay**
- [ ] **Batch normalisation and layer normalisation**
- [ ] **Convolutions and pooling**
- [ ] **A convolutional network for digits** — needs: convolutions
- [ ] **Residual connections**
- [ ] **Recurrent networks and backpropagation through time**
- [ ] **LSTM and GRU** — needs: recurrent networks
- [ ] **Autoencoders**

## Language models

- [ ] **Bigram and n-gram language models**
- [ ] **Tokenisation and byte-pair encoding** — needs: trie, priority queue · wild: tiktoken, SentencePiece
- [ ] **Word embeddings** (word2vec, skip-gram, negative sampling)
- [ ] **Attention** — needs: softmax, matrices
- [ ] **Self-attention and multi-head attention** — needs: attention
- [ ] **Positional encoding**
- [ ] **The transformer block** — needs: self-attention, layer normalisation, residual connections
- [ ] **A small GPT, trained on a small text** — needs: transformer block, tokenisation · wild: nanoGPT
- [ ] **Sampling** (greedy, temperature, top-k, top-p, beam search)
- [ ] **The key-value cache in generation** — needs: self-attention
- [ ] **Quantisation**
- [ ] **Low-rank adaptation (LoRA)** — needs: matrices

## Search, recommendation and retrieval

- [ ] **TF-IDF and BM25** — needs: inverted index · wild: Lucene
- [ ] **Cosine similarity and vector search**
- [ ] **Locality-sensitive hashing** — needs: hash map
- [ ] **HNSW approximate nearest neighbours** — needs: skip list, graphs · wild: hnswlib, Lucene
- [ ] **Product quantisation** — needs: k-means · wild: FAISS
- [ ] **Collaborative filtering and matrix factorisation**
- [ ] **PageRank** — needs: graphs, power iteration

## Reinforcement learning

- [ ] **Multi-armed bandits** (epsilon-greedy, UCB, Thompson sampling)
- [ ] **Markov decision processes and the Bellman equation**
- [ ] **Value iteration and policy iteration** — needs: dynamic programming
- [ ] **Q-learning and SARSA**
- [ ] **Policy gradients (REINFORCE)** — needs: gradient descent
- [ ] **Monte Carlo tree search** — wild: AlphaZero

## Classical AI search

- [ ] **Minimax and alpha-beta pruning**
- [ ] **A\* and heuristic search** — needs: priority queue
- [ ] **Constraint satisfaction** (backtracking, arc consistency)
- [ ] **Simulated annealing**
- [ ] **Genetic algorithms**

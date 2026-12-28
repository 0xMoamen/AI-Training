import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression,Ridge
from sklearn.preprocessing import PolynomialFeatures,StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error,mean_squared_error,r2_score,root_mean_squared_error
# Task 1 (A)
x = np.array([2, 5, 8, 10, 15, 18, 22, 25, 30, 35])
# x = x.reshape(-1,1)
y = np.array([105, 130, 158, 172, 210, 235, 268, 290, 325, 355])

m,b = 0,0
learning = 0.0001
epochs = 100000
n = len(x)

loss = []
for i in range(epochs):
    y_pred = m * x + b
    error = y - y_pred

    loss.append(np.mean(error**2))

    m_grad = (1 / n) * np.sum(x * error)
    b_grad = ( 1/ n) * np.sum(error)
    m -= learning * m_grad
    b -= learning * b_grad

print(f"m: {m:.2}, b: {b:.2f}") ## m: 7.7, b: 94.02
print(f"starting_loss {loss[0]}") ## starting_loss 56937.2
print(f"finishing_loss {loss[-1]}") ## finishing_loss 14.336719827057426


fig, (ax1, ax2) = plt.subplots(1, 2,figsize=(12, 5))

ax1.scatter(x, y, color="black")
ax1.plot(x, m * x + b, color="red")
ax1.set_title("Points")
ax1.set_xlabel ("Discount")
ax1.set_ylabel ("Sales")

# # Task 1 (B)
# ## What would happen to convergence if the learning rate were set far too high?
# ## the model will diverge for each update it will jump bigstep and will miss minimum loss
# ## What happens if the learning rate is far too low?
# ## the model will take small steps and will get more optimal solution but it will take more iteration which is more resources and time
ax2.set_xlabel("epoches")
ax2.set_ylabel("loss")
ax2.plot(range(epochs),loss,color="purple")

plt.show()
# x = x.reshape(-1,1)
# lm = LinearRegression()
# lm.fit(x,y)
# sciw = lm.coef_[0]
# scib = lm.intercept_
# print(f"Sci-W: {sciw:.2f} , Sci-B: {scib:.2f}") ## both are close , m: 7.7, b: 94.02 ~= Sci-W: 7.67 , Sci-B: 94.42

# print("\n\n")

# # Task 2 (A)
# x_train,x_test,y_train,y_test = train_test_split(x,y,test_size=0.2,random_state=67)

# degrees = [1,2,4,9]
# res = []

# std_scalar = StandardScaler()
# x_train_scalar= std_scalar.fit_transform(x_train)

# for degree in degrees:
#     poly = PolynomialFeatures(degree=degree,include_bias=False)
#     x_poly_train = poly.fit_transform(x_train_scalar)


#     poly_model = LinearRegression()
#     poly_model.fit(x_poly_train,y_train)
#     y_poly_pred = poly_model.predict(x_poly_train)

# # Task 2 (B)
#     mse = mean_squared_error(y_train,y_poly_pred)
#     rmse = root_mean_squared_error(y_train,y_poly_pred)
#     mae = mean_absolute_error(y_train,y_poly_pred)
#     r2 = r2_score(y_train,y_poly_pred)
#     res.append({
#         "Degree":round(degree,5),
#         "MSE":round(mse,5),
#         "MAE":round(mae,5),
#         "R2":round(r2,5),
#         "RMSE":round(rmse,5)
#     })

# metrics = pd.DataFrame(res)
# print(metrics)
# print("\n\n")
# # Task 2 (C)

# # which degree looks "best" on training data? 
# # degree of 9 because of the error = 0
# # Why misleading
# # because we work on the training data which the memorize because the high degree models have the ability to memorize the noises in the set
# # What happens from deg 1-9?
# # degree 1 , the model uses a straight line and wont fit all the points which cause underfitting
# # degree 2,4 the model add enough curving to fit the points 
# # degree 9 the model forces the line to pass through each points creating alot of curves which causes Overfitting


# #  Task 3 (A)
# x_train,x_test = x[:-3],x[-3:]
# y_train,y_test = y[:-3],y[-3:]

# # in larget dataset we split with ratio of 80:20 ; 80% for training and 20% for test

# #  Task 3  (B)
# alphas = [0.1,1,10]
# res = []
# poly = PolynomialFeatures(degree=9,include_bias=False)
# x_poly_train = poly.fit_transform(x_train)
# x_poly_test = poly.transform(x_test)

# std = StandardScaler()
# x_poly_train_scaled = std.fit_transform(x_poly_train)
# x_poly_test_scaled = std.transform(x_poly_test)



# for alpha in alphas:
#     ridge_model = Ridge(alpha=alpha)
#     ridge_model.fit(x_poly_train_scaled,y_train)

#     y_train_pred = ridge_model.predict(x_poly_train_scaled)

#     trainmae = mean_absolute_error(y_train,y_train_pred)
#     trainmse = mean_squared_error(y_train,y_train_pred)
#     trainrmse = root_mean_squared_error(y_train,y_train_pred)
#     trainr2 = r2_score(y_train,y_train_pred)

#     y_test_pred = ridge_model.predict(x_poly_test_scaled)

#     testmse = mean_squared_error(y_test,y_test_pred)
#     testmae = mean_absolute_error(y_test,y_test_pred)
#     testrmse = root_mean_squared_error(y_test,y_test_pred)
#     testr2 = r2_score(y_test,y_test_pred)

#     res.append({
#         "Alpha":alpha,
#         "TR_MSE":round(trainmse,3),
#         "TR_MAE":round(trainmae,3),
#         "TR_R2":round(trainr2,3),
#         "TR_RMSE":round(trainrmse,3),

#         "TE_MSE":round(testmse,3),
#         "TE_MAE":round(testmae,3),
#         "TE_R2":round(testr2,3),
#         "TE_RMSE":round(testrmse,3)
#     })

# df = pd.DataFrame(res)
# print(df)

# # Task 3 (C)
# # as we increase alpha we increase the penalty we lower the coef to close to zero to to flatten it more and reduce the curves 
# # for the bias-variance tradeoff, increasing the alpha increases the bias make it more flat and decreases the variance to stop overfitting

# # Task 3 (D)
# # Degree 2 or 4 Polynomial with ridge reg 
# # because of low MSE and MAE and High R2 and its good because its predicting new data not memorize it 
#These are the saved settings used for normal forecast requests
#Each order is (p, d, q) d=0 gives an ARMA model. where d=1 gives an ARIMA model
#with_intercept=True includes a constant in the model, while with_intercept=False excludes it.
MODEL_ORDERS = {  #store one model configuration for each sensor column
    "Co2_ppm": {"order": (1, 0, 2), "with_intercept": True},
    "Temperature_C": {"order": (2, 0, 2), "with_intercept": True}, 
    "Humidity_percent": {"order": (2, 0, 2), "with_intercept": True}, 
}  
ALPHA = 0.2
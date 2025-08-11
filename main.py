import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error
from datetime import datetime, timedelta
import requests

# Synthetic Data Generation
def generate_synthetic_data(n_samples=100):
    data = {
        'timestamp': [datetime.now() + timedelta(hours=i) for i in range(n_samples)],
        'latitude': np.random.uniform(34.0, 34.1, n_samples),  # Example latitude range
        'longitude': np.random.uniform(-118.2, -118.1, n_samples), # Example longitude range
        'PM2.5': np.random.uniform(5, 50, n_samples),
        'PM10': np.random.uniform(10, 100, n_samples),
        'O3': np.random.uniform(10, 60, n_samples),
        'NO2': np.random.uniform(5, 40, n_samples),
        'CO': np.random.uniform(0.1, 2, n_samples),
        'temperature': np.random.uniform(15, 30, n_samples),
        'humidity': np.random.uniform(40, 80, n_samples),
        'wind_speed': np.random.uniform(0, 10, n_samples),
        'traffic_volume': np.random.uniform(500, 2000, n_samples)
    }
    return pd.DataFrame(data)

# AQI Calculation (Simplified)
def calculate_aqi(pm25):
    if pm25 <= 12.0:
        return int((50/12.0) * pm25)
    elif pm25 <= 35.4:
        return int(((100-51)/(35.4-12.1)) * (pm25 - 12.1) + 51)
    elif pm25 <= 55.4:
        return int(((150-101)/(55.4-35.5)) * (pm25 - 35.5) + 101)
    elif pm25 <= 150.4:
        return int(((200-151)/(150.4-55.5)) * (pm25 - 55.5) + 151)
    elif pm25 <= 250.4:
        return int(((300-201)/(250.4-150.5)) * (pm25 - 150.5) + 201)
    elif pm25 <= 350.4:
        return int(((400-301)/(350.4-250.5)) * (pm25 - 250.5) + 301)
    elif pm25 <= 500.4:
        return int(((500-401)/(500.4-350.5)) * (pm25 - 350.5) + 401)
    else:
        return 500

# Weather Data Fetching (Dummy - Replace with API call)
def fetch_weather_data(latitude, longitude):
    # In a real application, this would make an API call
    # to a weather service (e.g., OpenWeatherMap)
    # For demonstration, return synthetic weather data
    return {
        'temperature': np.random.uniform(15, 35),
        'humidity': np.random.uniform(30, 90),
        'wind_speed': np.random.uniform(0, 15)
    }

# Main Function
def main():
    # 1. Data Acquisition
    df = generate_synthetic_data(n_samples=100)

    # 2. Feature Engineering
    df['aqi'] = df['PM2.5'].apply(calculate_aqi)
    df['hour'] = df['timestamp'].dt.hour
    df['day_of_week'] = df['timestamp'].dt.dayofweek

    # 3. Model Training
    features = ['PM2.5', 'PM10', 'O3', 'NO2', 'CO', 'temperature', 'humidity', 'wind_speed', 'traffic_volume', 'hour', 'day_of_week']
    target = 'aqi'

    X = df[features]
    y = df[target]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    # 4. Prediction
    y_pred = model.predict(X_test)

    # 5. Evaluation
    mse = mean_squared_error(y_test, y_pred)
    print(f"Mean Squared Error: {mse}")

    # 6. Future AQI Prediction (Example)
    future_data = {
        'timestamp': [datetime.now() + timedelta(hours=1)],
        'latitude': [34.0522],
        'longitude': [-118.2437],
        'PM2.5': [25],
        'PM10': [50],
        'O3': [30],
        'NO2': [20],
        'CO': [0.5],
        'temperature': [25],
        'humidity': [60],
        'wind_speed': [5],
        'traffic_volume': [1000]
    }
    future_df = pd.DataFrame(future_data)
    future_df['hour'] = future_df['timestamp'].dt.hour
    future_df['day_of_week'] = future_df['timestamp'].dt.dayofweek
    future_X = future_df[features]
    future_aqi_pred = model.predict(future_X)
    print(f"Predicted Future AQI: {future_aqi_pred[0]:.2f}")

if __name__ == "__main__":
    main()
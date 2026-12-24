import pandas as pd
import statsmodels.api as sm
import matplotlib.pyplot as plt
import warnings

# Suppress warnings from statsmodels to keep the output clean
warnings.filterwarnings("ignore")

print("Starting Seasonal Demand Forecast using SARIMA model...")

# --- 1. Load and Prepare the Data ---
print("Step 1: Loading and preparing the time-series data...")
# Load the cleaned data from the Excel file you already created
try:
    df = pd.read_excel('FINAL_Seasonal_Analysis_Report.xlsx', sheet_name='Cleaned_Full_Data')
except FileNotFoundError:
    print("Error: 'FINAL_Seasonal_Analysis_Report.xlsx' not found.")
    print("Please make sure you have run the 'final_seasonal_analysis_corrected.py' script first.")
    exit()

# Convert 'Purchase_Date' to datetime objects
df['Purchase_Date'] = pd.to_datetime(df['Purchase_Date'])

# Create a time series by aggregating total revenue by month
# Set the Purchase_Date as the index for time-series analysis
df.set_index('Purchase_Date', inplace=True)

# Resample the data to a monthly frequency, summing up the revenue for each month
monthly_sales = df['Total_Revenue'].resample('MS').sum()

# The model needs data even for months with zero sales, so fill any gaps
monthly_sales = monthly_sales.asfreq('MS', fill_value=0)

print(f"Data prepared. Time series has {len(monthly_sales)} monthly data points.")

# --- 2. Build and Train the SARIMA Model ---
print("Step 2: Building and training the SARIMA model...")
# SARIMA parameters are (p,d,q) for non-seasonal and (P,D,Q,m) for seasonal components.
# (p,d,q): Standard ARIMA parameters for trend.
# (P,D,Q,m): Seasonal parameters. 'm=12' indicates a yearly seasonal cycle (12 months).
# We use common starting parameters. Finding the absolute best ones is a complex task,
# but these are excellent for demonstrating the model's capability.
sarima_model = sm.tsa.statespace.SARIMAX(
    monthly_sales,
    order=(1, 1, 1),
    seasonal_order=(1, 1, 1, 12),
    enforce_stationarity=False,
    enforce_invertibility=False
)

# Fit the model to the data
results = sarima_model.fit(disp=False)
print("Model training complete.")

# --- 3. Generate the Forecast ---
print("Step 3: Generating a 12-month future forecast...")
# Generate a forecast for the next 12 months
forecast = results.get_forecast(steps=12)

# Get the predicted mean values and the confidence intervals
predicted_mean = forecast.predicted_mean
confidence_intervals = forecast.conf_int()

# --- 4. Visualize and Save the Forecast ---
print("Step 4: Visualizing the results and saving the chart...")
plt.style.use('seaborn-v0_8-whitegrid')
fig, ax = plt.subplots(figsize=(15, 8))

# Plot historical data
ax.plot(monthly_sales.index, monthly_sales, label='Historical Monthly Sales', color='#005B96')

# Plot the forecast
ax.plot(predicted_mean.index, predicted_mean, label='Forecasted Sales', color='#FF6F61')

# Plot the confidence interval (the area of uncertainty)
ax.fill_between(
    confidence_intervals.index,
    confidence_intervals.iloc[:, 0],
    confidence_intervals.iloc[:, 1],
    color='pink',
    alpha=0.5,
    label='95% Confidence Interval'
)

# Formatting the plot
ax.set_title('Seasonal Sales Forecast for the Next 12 Months', fontsize=18, fontweight='bold')
ax.set_xlabel('Date', fontsize=12)
ax.set_ylabel('Total Revenue (₹)', fontsize=12)
ax.legend(loc='upper left', fontsize=10)
plt.grid(True, which='both', linestyle='--', linewidth=0.5)

# Save the chart to a file
output_chart_filename = 'Seasonal_Demand_Forecast.png'
plt.savefig(output_chart_filename, dpi=300, bbox_inches='tight')

print(f"\nForecast complete! A new chart has been saved as '{output_chart_filename}'.")
print("This chart shows the model's prediction for the next 12 months, including seasonal peaks.")

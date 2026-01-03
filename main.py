import json
from google.cloud import bigquery
import functions_framework

# Initialize the BigQuery Client
client = bigquery.Client()

@functions_framework.http
def frostguard_processor(request):
    """
    HTTP Cloud Function that receives telemetry data 
    and streams it into BigQuery.
    """
    try:
        # 1. Parse JSON data from the incoming HTTP request
        data = request.get_json(silent=True)
        
        if not data:
            return "Error: No JSON data received", 400

        # 2. Reference the BigQuery table using your actual IDs from image_6c1c80.png
        # Project: frostguard-483213 | Dataset: logistic_db | Table: shipment_logs
        table_id = "frostguard-483213.logistic_db.shipment_logs"
        
        # 3. Insert the data into BigQuery
        errors = client.insert_rows_json(table_id, [data])
        
        if not errors:
            print(f"Data ingested successfully for Shipment: {data.get('shipment_id')}")
            return f"Success: Data saved for {data.get('shipment_id')}", 200
        else:
            print(f"BigQuery Errors: {errors}")
            return f"BigQuery Insertion Error: {errors}", 500
            
    except Exception as e:
        print(f"Failed to process message: {str(e)}")
        return f"Internal Server Error: {str(e)}", 500
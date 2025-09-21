import functions_framework
import json
from google.cloud import discoveryengine_v1

# --- IMPORTANT: REPLACE THESE VALUES ---
PROJECT_ID = "tour-itinerary-471912"
LOCATION = "global" 
# This has changed: Find your Data Store ID in the Google Cloud Console
# It's often similar to your old Engine ID.
DATA_STORE_ID = "hotels-ds_1757837009350" 
# -----------------------------------------

@functions_framework.http
def find_options(request):
    """
    HTTP Cloud Function that queries the Vertex AI Search engine.
    """
    request_json = request.get_json(silent=True)
    if not request_json or 'query' not in request_json:
        return (json.dumps({"error": "Bad Request: JSON body with 'query' key is required."}), 400, {'Content-Type': 'application/json'})

    query = request_json['query']

    try:
        client = discoveryengine_v1.SearchServiceClient()

        # CORRECTED (MODERN) WAY TO BUILD THE PATH
        # The path now uses a 'data_store' instead of 'engine' and 'collection'.
        serving_config = client.serving_config_path(
            project=PROJECT_ID,
            location=LOCATION,
            data_store=DATA_STORE_ID,
            serving_config="default_serving_config",
        )


        search_request = discoveryengine_v1.SearchRequest(
            serving_config=serving_config,
            query=query,
            page_size=5, 
        )

        response = client.search(request=search_request)

        results_list = []
        for result in response.results:
            # The .struct_data attribute holds the document's fields
            result_data = dict(result.document.struct_data)
            results_list.append(result_data)

        return (json.dumps(results_list), 200, {'Content-Type': 'application/json'})

    except Exception as e:
        error_message = {"error": f"An unexpected error occurred: {str(e)}"}
        return (json.dumps(error_message), 500, {'Content-Type': 'application/json'})
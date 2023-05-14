DB_PATH = '/mnt/c/PoC/study/mlFlowAssignment/data/db/'
DB_FILE_NAME = '01_data_cleaning.db'

SCRIPTS_OUTPUT='/mnt/c/PoC/study/mlFlowAssignment/data/03_inference_pipeline/'
DB_FILE_MLFLOW = '/mnt/c/PoC/study/mlFlowAssignment/data/db/02_mlflow_production.db'

FILE_PATH = '/mnt/c/PoC/study/mlFlowAssignment/data/03_inference_pipeline/leadscoring_inference.csv'

TRACKING_URI = "http://localhost:5000"

# experiment, model name and stage to load the model from mlflow model registry
MODEL_NAME = 'LightGBM'
STAGE = 'production'
EXPERIMENT = 'mlflow_production'


ONE_HOT_ENCODED_FEATURES = ['total_leads_droppped', 'city_tier', 'first_platform_c_Level8', 'first_platform_c_others','first_platform_c_Level2','first_utm_medium_c_others','first_utm_medium_c_Level13', 'first_utm_medium_c_Level0','first_platform_c_Level7', 'first_platform_c_Level0']

# list of features that need to be one-hot encoded
FEATURES_TO_ENCODE = ['first_platform_c', 'first_utm_medium_c','first_utm_source_c']

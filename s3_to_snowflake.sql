
CREATE STORAGE INTEGRATION S3_INT
TYPE = EXTERNAL_STAGE
STORAGE_PROVIDER = 'S3'
ENABLED = TRUE
STORAGE_AWS_ROLE_ARN ='arn:aws:iam::879022683736:role/snowpipe_s3_bucket_role'
STORAGE_ALLOWED_LOCATIONS =
('s3://assignment-pipeline-2026/dataco_orders/');


DESC INTEGRATION S3_INT;

SELECT SYSTEM$VALIDATE_STORAGE_INTEGRATION(
    'S3_INT',
    's3://assignment-pipeline-2026/dataco_orders/',
    'dataco_orders.csv',
    'READ'
);


CREATE OR REPLACE FILE FORMAT csv_file_format
TYPE = CSV
FIELD_DELIMITER = ','
PARSE_HEADER = TRUE
FIELD_OPTIONALLY_ENCLOSED_BY = '"'
NULL_IF = ('NULL', 'null', '');

create or replace stage assignment_stage
    URL = 's3://assignment-pipeline-2026/dataco_orders/'
    STORAGE_INTEGRATION = S3_INT
    FILE_FORMAT = csv_file_format;

list @assignment_stage;

CREATE OR REPLACE TABLE dataco_orders (
  type                          VARCHAR,
  days_for_shipping_real        NUMBER,
  days_for_shipment_scheduled   NUMBER,
  benefit_per_order             FLOAT,
  sales_per_customer            FLOAT,
  delivery_status               VARCHAR,
  late_delivery_risk            NUMBER,
  category_id                   NUMBER,
  category_name                 VARCHAR,
  customer_city                 VARCHAR,
  customer_country              VARCHAR,
  customer_email                VARCHAR,
  customer_fname                VARCHAR,
  customer_id                   NUMBER,
  customer_lname                VARCHAR,
  customer_password             VARCHAR,
  customer_segment              VARCHAR,
  customer_state                VARCHAR,
  customer_street               VARCHAR,
  customer_zipcode              VARCHAR,
  department_id                 NUMBER,
  department_name               VARCHAR,
  latitude                      FLOAT,
  longitude                     FLOAT,
  market                        VARCHAR,
  order_city                    VARCHAR,
  order_country                 VARCHAR,
  order_customer_id             NUMBER,
  order_date_dateorders         VARCHAR,
  order_id                      NUMBER,
  order_item_cardprod_id        NUMBER,
  order_item_discount           FLOAT,
  order_item_discount_rate      FLOAT,
  order_item_id                 NUMBER,
  order_item_product_price      FLOAT,
  order_item_profit_ratio       FLOAT,
  order_item_quantity           NUMBER,
  sales                         FLOAT,
  order_item_total              FLOAT,
  order_profit_per_order        FLOAT,
  order_region                  VARCHAR,
  order_state                   VARCHAR,
  order_status                  VARCHAR,
  order_zipcode                 VARCHAR,
  product_card_id               NUMBER,
  product_category_id           NUMBER,
  product_description           VARCHAR,
  product_image                 VARCHAR,
  product_name                  VARCHAR,
  product_price                 FLOAT,
  product_status                NUMBER,
  shipping_date_dateorders      VARCHAR,
  shipping_mode                 VARCHAR
);

select * from dataco_orders;


create or replace pipe dataco_pipe
auto_ingest=TRUE
as
copy into dataco_orders
from @assignment_stage
file_format=(format_name='csv_file_format')
match_by_column_name=case_insensitive;

desc pipe dataco_pipe;


ALTER PIPE dataco_pipe REFRESH;

SELECT COUNT(*) FROM dataco_orders;

SHOW PIPES;

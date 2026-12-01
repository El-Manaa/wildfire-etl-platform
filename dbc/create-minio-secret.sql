LOAD httpfs;
CREATE PERSISTENT SECRET IF NOT EXISTS minio (
    TYPE S3,
    KEY_ID 'admin',
    SECRET 'password123',
    ENDPOINT 'localhost:9090',
    USE_SSL false,
    URL_STYLE 'path'
);


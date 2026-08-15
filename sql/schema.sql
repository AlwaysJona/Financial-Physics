CREATE TABLE assets (
    asset_id SERIAL PRIMARY KEY,
    ticker varchar(5) NOT NULL UNIQUE,
    name text,
    asset_type varchar(20),
    exchange varchar(20),
    currency varchar(5)
);

CREATE TABLE market_data (
    asset_id int NOT NULL REFERENCES assets(asset_id),
    timestamp timestamp NOT NULL,
    open real,
    high real,
    low real,
    close real,
    volume BIGINT,

    PRIMARY KEY (asset_id, timestamp)
);

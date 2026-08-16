CREATE TABLE assets (
    asset_id SERIAL PRIMARY KEY,
    ticker varchar(5) NOT NULL UNIQUE,
    name text,
    asset_type varchar(20),
    exchange varchar(20),
    currency varchar(5)
);

CREATE TABLE market_data (
    -- creates link between the two tables
    asset_id int NOT NULL REFERENCES assets(asset_id),
    timestamp DATE NOT NULL,
    open real,
    high real,
    low real,
    close real,
    volume BIGINT,
    -- this combination is unique
    PRIMARY KEY (asset_id, timestamp) 
);

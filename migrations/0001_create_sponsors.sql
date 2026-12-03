CREATE TABLE sponsors (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name text NOT NULL,
    town text NOT NULL,
    county text NOT NULL,
    rating text NOT NULL,
    route text NOT NULL
);

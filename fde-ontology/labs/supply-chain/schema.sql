CREATE TABLE order_line (
    tenant text NOT NULL,
    id text NOT NULL,
    sku text NOT NULL,
    warehouse text NOT NULL,
    needed integer NOT NULL CHECK (needed > 0),
    promised_at timestamptz NOT NULL,
    version integer NOT NULL DEFAULT 1,
    PRIMARY KEY (tenant, id)
);

CREATE TABLE inventory (
    tenant text NOT NULL,
    sku text NOT NULL,
    warehouse text NOT NULL,
    available integer NOT NULL CHECK (available >= 0),
    observed_at timestamptz NOT NULL,
    version integer NOT NULL DEFAULT 1,
    PRIMARY KEY (tenant, sku, warehouse)
);

CREATE TABLE inventory_event (
    tenant text NOT NULL,
    event_id text NOT NULL,
    sku text NOT NULL,
    warehouse text NOT NULL,
    available integer NOT NULL CHECK (available >= 0),
    observed_at timestamptz NOT NULL,
    recorded_at timestamptz NOT NULL DEFAULT clock_timestamp(),
    PRIMARY KEY (tenant, event_id),
    UNIQUE (tenant, sku, warehouse, observed_at)
);

CREATE TABLE proposal (
    id uuid PRIMARY KEY,
    tenant text NOT NULL,
    order_id text NOT NULL,
    order_version integer NOT NULL,
    inventory_version integer NOT NULL,
    quantity integer NOT NULL CHECK (quantity > 0),
    evidence jsonb NOT NULL,
    created_by text NOT NULL,
    approved_by text,
    expires_at timestamptz,
    receipt text,
    status text NOT NULL DEFAULT 'draft'
        CHECK (status IN ('draft', 'approved', 'stale', 'pending', 'committed')),
    FOREIGN KEY (tenant, order_id) REFERENCES order_line(tenant, id)
);

CREATE UNIQUE INDEX proposal_snapshot_dedup
    ON proposal(tenant, order_id, order_version, inventory_version)
    WHERE status <> 'stale';

CREATE UNIQUE INDEX proposal_one_active ON proposal(tenant, order_id)
    WHERE status IN ('approved', 'pending', 'committed');

CREATE TABLE operation_audit (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    tenant text NOT NULL,
    actor text NOT NULL,
    event text NOT NULL,
    target text NOT NULL,
    details jsonb NOT NULL,
    recorded_at timestamptz NOT NULL DEFAULT clock_timestamp()
);

CREATE TABLE write_policy (
    singleton boolean PRIMARY KEY CHECK (singleton),
    enabled boolean NOT NULL
);

-- The mock ERP writes here through a separate database connection and transaction.
CREATE SCHEMA mock_erp;
CREATE TABLE mock_erp.receipt (
    operation_id uuid PRIMARY KEY,
    tenant text NOT NULL,
    order_id text NOT NULL,
    quantity integer NOT NULL CHECK (quantity > 0),
    receipt text NOT NULL UNIQUE
);

INSERT INTO write_policy VALUES (true, true);

INSERT INTO order_line (tenant, id, sku, warehouse, needed, promised_at) VALUES
    ('north', 'O-100', 'SKU-01', 'WH-1', 20, now() + interval '1 day'),
    ('north', 'O-200', 'SKU-02', 'WH-1', 30, now() + interval '2 days'),
    ('north', 'O-300', 'SKU-03', 'WH-1', 15, now() + interval '3 days'),
    ('north', 'O-400', 'SKU-04', 'WH-1', 10, now() + interval '1 day'),
    ('north', 'O-500', 'SKU-05', 'WH-1', 15, now() + interval '1 day'),
    ('north', 'O-600', 'SKU-06', 'WH-1', 10, now() + interval '1 day'),
    ('north', 'O-700', 'SKU-07', 'WH-1', 9, now() + interval '1 day'),
    ('south', 'O-100', 'SKU-01', 'WH-1', 12, now() + interval '1 day'),
    ('south', 'O-900', 'SKU-09', 'WH-1', 12, now() + interval '1 day');

INSERT INTO inventory (tenant, sku, warehouse, available, observed_at) VALUES
    ('north', 'SKU-01', 'WH-1', 8, now()),
    ('north', 'SKU-02', 'WH-1', 5, now()),
    ('north', 'SKU-03', 'WH-1', 4, now()),
    ('north', 'SKU-04', 'WH-1', 10, now()),
    ('north', 'SKU-05', 'WH-1', 4, now() - interval '2 days'),
    ('north', 'SKU-06', 'WH-1', 1, now()),
    ('north', 'SKU-07', 'WH-1', 2, now()),
    ('south', 'SKU-01', 'WH-1', 2, now()),
    ('south', 'SKU-09', 'WH-1', 12, now());

INSERT INTO inventory_event (tenant, event_id, sku, warehouse, available, observed_at)
    SELECT tenant, 'seed-' || sku, sku, warehouse, available, observed_at FROM inventory;

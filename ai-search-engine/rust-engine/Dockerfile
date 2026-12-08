FROM rust:latest AS builder

WORKDIR /app

# Cache dependencies in a separate layer
COPY Cargo.toml ./
RUN mkdir src && echo "fn main() {}" > src/main.rs \
    && cargo fetch \
    && cargo build --release 2>/dev/null || true \
    && rm -rf src

# Build the real source
COPY src ./src
# Touch main.rs so cargo rebuilds the binary
RUN touch src/main.rs && cargo build --release

# ── Runtime image ───────────────────────────────────────────
FROM debian:bookworm-slim
RUN apt-get update \
    && apt-get install -y --no-install-recommends ca-certificates curl \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY --from=builder /app/target/release/rust-engine .

EXPOSE 9000
# Support both PORT and RUST_PORT env vars
CMD ["sh", "-c", "PORT=${RUST_PORT:-${PORT:-9000}} ./rust-engine"]

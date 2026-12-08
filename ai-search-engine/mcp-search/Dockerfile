# ── Stage 1: build free-search-mcp from source ───────────────────────────────
FROM rust:1.98-slim-bookworm AS builder

RUN apt-get update && apt-get install -y --no-install-recommends git cmake build-essential pkg-config libssl-dev libclang-dev \
    && rm -rf /var/lib/apt/lists/*

RUN git clone --depth 1 --branch v1.0.1 \
    https://github.com/sweetcornna/free-search-mcp.git /src

WORKDIR /src
RUN CARGO_BUILD_JOBS=2 CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=8 cargo build --release

# ── Stage 2: minimal runtime image ───────────────────────────────────────────
FROM gcr.io/distroless/cc-debian12:nonroot

COPY --from=builder /src/target/release/free-search-mcp /usr/local/bin/free-search-mcp

EXPOSE 8000

ENTRYPOINT ["/usr/local/bin/free-search-mcp"]

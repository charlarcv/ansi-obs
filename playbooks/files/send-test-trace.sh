#!/bin/bash
# Plays the part of an application: sends one span to the local collector over OTLP/HTTP.
TRACE_ID=$(openssl rand -hex 16)
SPAN_ID=$(openssl rand -hex 8)
START=$(date +%s%N)
END=$((START + 250000000))

curl -s -X POST http://localhost:4318/v1/traces \
  -H 'Content-Type: application/json' \
  -d "{
  \"resourceSpans\": [{
    \"resource\": {\"attributes\": [{\"key\": \"service.name\", \"value\": {\"stringValue\": \"lab-test-app\"}}]},
    \"scopeSpans\": [{
      \"spans\": [{
        \"traceId\": \"$TRACE_ID\",
        \"spanId\": \"$SPAN_ID\",
        \"name\": \"GET /checkout\",
        \"kind\": 2,
        \"startTimeUnixNano\": \"$START\",
        \"endTimeUnixNano\": \"$END\"
      }]
    }]
  }]
}"
echo
echo "sent trace $TRACE_ID"

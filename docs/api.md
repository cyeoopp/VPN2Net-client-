# Control Server API

Base: `/api/v1`

## GET /health
Response:
```json
{"status":"ok"}
```

## POST /devices/register
Request:
```json
{"device_name":"macbook","public_key":"xxx","platform":"darwin"}
```
Response:
```json
{"device_id":"dev-1","allocated_ip":"10.66.66.2/32","status":"registered"}
```

## GET /devices
Response:
```json
[
  {
    "device_id":"dev-1",
    "device_name":"macbook",
    "public_key":"xxx",
    "platform":"darwin",
    "allocated_ip":"10.66.66.2/32",
    "status":"registered"
  }
]
```

## POST /devices/{device_id}/generate-config
Response:
```json
{
  "config_text":"[Interface]...",
  "version":1
}
```

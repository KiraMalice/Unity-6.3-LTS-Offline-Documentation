---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application.AdvertisingIdentifierCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application.AdvertisingIdentifierCallback.html"
source_sha256: fb508334f68cc9f4c37c1fac3d0bd3141f9257ca237c9c3804935d6f98032c76
---

# [Application](Application.md).AdvertisingIdentifierCallback

## Declaration

```csharp
public delegate void AdvertisingIdentifierCallback(string advertisingId,
bool trackingEnabled,
string errorMsg);
```

### Parameters

| Parameter | Description |
| --- | --- |
| advertisingId | Advertising ID. |
| trackingEnabled | Indicates whether the user has chosen to limit ad track. |
| errorMsg | Error message. |

### Description

Delegate method for fetching advertising ID.

Additional resources:[Application.RequestAdvertisingIdentifierAsync](Application.RequestAdvertisingIdentifierAsync.md)

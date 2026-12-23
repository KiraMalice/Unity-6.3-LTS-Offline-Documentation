---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LocationInfo-altitude.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LocationInfo-altitude.html"
source_sha256: 7c26d29da222ff065187a68731bc68d3e8be74cc38a0483a8aa51e71e165defb
---

# [LocationInfo](LocationInfo.md).altitude

## Declaration

```csharp
public float altitude;
```

### Description

The altitude of the device's geographical location in meters.

The altitude value can vary per platform based on the coordinate reference system each platform uses.

- **Android**, **UWP**, **Web**: The altitude is measured relative to the WGS84 (World Geodetic System 1984) ellipsoid.
- **iOS**: The altitude is measured relative to mean sea level, as provided by the [CLLocation API (Apple)](https://developer.apple.com/documentation/corelocation/cllocation).

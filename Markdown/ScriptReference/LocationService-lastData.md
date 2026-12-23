---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LocationService-lastData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LocationService-lastData.html"
source_sha256: ec1ecf71f3d8c93cd4201022fa031dcdfd16f2725c0d463d3f833b2ce08c9cd1
---

# [LocationService](LocationService.md).lastData

## Declaration

```csharp
public LocationInfo lastData;
```

### Description

The last geographical location that the device registered.

Before you access this property, call [Start()](LocationService.Start.md) in [Input.location](Input-location.md) to start the location service.  
  
**Note**: On WebGL, this value is 0 or null if the browser has no implementation for it.

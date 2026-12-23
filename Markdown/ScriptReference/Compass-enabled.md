---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Compass-enabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Compass-enabled.html"
source_sha256: 9fd022d157367405426f0c1575abb77dfdba6fe5d4b7280d37c92e74afc93ca3
---

# [Compass](Compass.md).enabled

## Declaration

```csharp
public bool enabled;
```

### Description

Use to enable or disable compass. Note, that if you want `Input.compass.trueHeading` property to contain a valid value, you must also enable location updates. To do this, call `Input.location.Start()`.  
  
**Note**: On the web platform, the compass is available only with an HTTPS connection, except during development when you might use http://localhost.

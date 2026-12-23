---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.Provider.XRStats.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.Provider.XRStats.html"
source_sha256: d07d9ed2420aa1d4585475acb00621225fa2e678b31da68c9c3d038113f30d1f
---

# XRStats

class in
UnityEngine.XR.Provider

/

Implemented in:[UnityEngine.XRModule](UnityEngine.XRModule.md)

## Declaration

```csharp

```

### Description

Provides timing and other statistics from XR subsystems.

The XRStats class allows XR SDK providers to expose timing and other statistics related to their XR subsystems. Such statistics can be used by XR application developers for profiling and making dynamic performance adjustments. For example, an application could dynamically adjust properties like [XRSettings.eyeTextureResolutionScale](XR.XRSettings-eyeTextureResolutionScale.md) or [XRSettings.renderViewportScale](XR.XRSettings-renderViewportScale.md) at run time to improve performance based on statistics provided by an XR subsystem.  
  
`Note:` XR SDK providers can use this class to provide their own, device-specific class for reporting statistics. XR application developers should not need to use the XRStats class directly.

### Static Methods

| Method | Description |
| --- | --- |
| [TryGetStat](XR.Provider.XRStats.TryGetStat.md) | Retrieve a statistic for an XR subsystem. |

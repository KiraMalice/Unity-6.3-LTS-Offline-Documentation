---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDevice-fovZoomFactor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDevice-fovZoomFactor.html"
source_sha256: e5dea90111d7b258797291d3cad6f6b6037d4c6c03f6a8fdb95d3350cff4a281
---

**Method group is Obsolete**

# [XRDevice](XR.XRDevice.md).fovZoomFactor

## Declaration

```csharp
Obsolete 

public static float fovZoomFactor;
```

### Description

Zooms the XR projection.

Set this to zoom the XR projection matrix by scaling the viewing frustum. The value is clamped so that it will never fall below 1.0f.
For asymmetric XR projections, setting the FoV doesn't make sense, so use this property to scale the frustum half angles uniformly by a single value.  
  
For example: A symmetric frustum starting with an FoV of 90 degrees, an fovZoomFactor of 2 will scale the viewing frustum so that it has an FoV of 45 degrees.

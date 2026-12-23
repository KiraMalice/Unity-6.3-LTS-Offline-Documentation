---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Light-forceVisible.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Light-forceVisible.html"
source_sha256: bfff8be42299ac004a67929b2930ddaf400d8cec3251cd635607d7ad9f1560d3
---

# [Light](Light.md).forceVisible

[Switch to Manual](../Manual/class-Light.md "Go to Light Component in the Manual")

## Declaration

```csharp
public bool forceVisible;
```

### Description

Force a light to be visible even if outside the view frustum.

This is used for with system that require to get lights not cull by the view frustum such as realtime GI system.

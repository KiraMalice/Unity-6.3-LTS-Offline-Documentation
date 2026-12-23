---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Light-shadowResolution.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Light-shadowResolution.html"
source_sha256: f6111086da65fab9f2f63acf5b2dc711455d11c37728d54176aa4660d785d20a
---

# [Light](Light.md).shadowResolution

[Switch to Manual](../Manual/class-Light.md "Go to Light Component in the Manual")

## Declaration

```csharp
public Rendering.LightShadowResolution shadowResolution;
```

### Description

The resolution of the shadow map. Change it to balance shadow visual quality and performance.

Affects how sharp and detailed shadows look and directly impacts GPU usage and frame rate. The result is most visible on shadow edges.  
  
**Important**: This API is compatible only with the Built-In Render Pipeline.

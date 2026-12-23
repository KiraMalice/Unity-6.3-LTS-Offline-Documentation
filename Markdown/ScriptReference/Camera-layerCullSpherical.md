---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera-layerCullSpherical.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera-layerCullSpherical.html"
source_sha256: b3aee0df419f47f937a96ff8d3ce0297736dfdc38f63957b37f70787df8f391e
---

# [Camera](Camera.md).layerCullSpherical

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public bool layerCullSpherical;
```

### Description

How to perform per-layer culling for a Camera.

Normally this type of culling is performed by moving the Camera's far plane closer to the eye. By setting this
value to true, the culling is instead based on spherical distance. The benefit is that rotating on the same spot
does not affect which objects are visible.  
  
This API is only available with the Built-in renderer.  
  
Additional resources: [layerCullDistances](Camera-layerCullDistances.md).

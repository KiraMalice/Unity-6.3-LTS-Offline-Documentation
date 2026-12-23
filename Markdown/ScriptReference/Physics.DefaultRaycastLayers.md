---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics.DefaultRaycastLayers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics.DefaultRaycastLayers.html"
source_sha256: b78146e5d252a4b611ba64a12c3b2c8606a4050147723302f384a0a5143bae13
---

# [Physics](Physics.md).DefaultRaycastLayers

## Declaration

```csharp
public static int DefaultRaycastLayers;
```

### Description

Layer mask constant to select default raycast layers.

This can be used in the layermask field of [Physics.Raycast](Physics.Raycast.md) and other
methods to select the default raycast layers. The default layers are all layers except for the ignore raycast layer.  
  
Additional resources: [Physics.AllLayers](Physics.AllLayers.md), [Physics.IgnoreRaycastLayer](Physics.IgnoreRaycastLayer.md).

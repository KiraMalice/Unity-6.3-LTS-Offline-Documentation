---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRSettings-renderViewportScale.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRSettings-renderViewportScale.html"
source_sha256: 5cfc6a34f91b8a415667af1326c390d26995996e72b9ee7fee4432c478370236
---

# [XRSettings](XR.XRSettings.md).renderViewportScale

## Declaration

```csharp
public static float renderViewportScale;
```

### Description

Controls how much of the allocated eye texture should be used for rendering.

Valid range is 0.0 to 1.0. This value can be changed at runtime without reallocating eye textures. Therefore it is useful for dynamically adjusting eye render resolution. This value cannot be changed while cameras are being rendered. Attempts to change the value during rendering will be ignored and an error will be logged. Changes made during gameplay updates won't be applied until the next frame.  
  
Some XR platforms might not immediately use this value, or ignore it.
To check the current applied viewport scale, use [XRSettings.appliedRenderViewportScale](XR.XRSettings-appliedRenderViewportScale.md).  
  
This value does not support deferred rendering. Attempts to change the value in the presence of a camera using deferred rendering will be ignored and an error will be logged.

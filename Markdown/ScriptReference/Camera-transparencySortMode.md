---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera-transparencySortMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera-transparencySortMode.html"
source_sha256: 2c62498f6683474ef91b9cb12d4d00d62758db8e8a4258a33dee97687620c541
---

# [Camera](Camera.md).transparencySortMode

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public TransparencySortMode transparencySortMode;
```

### Description

Transparent object sorting mode.

By default, perspective Cameras sort objects based on distance from Camera position
to the object pivot; and orthographic Cameras sort based on distance along the view direction.  
  
If you're making a 2D game with a perspective Camera, you might want to use [TransparencySortMode.Orthographic](TransparencySortMode.Orthographic.md)
sort mode so that objects are sorted based on distance along the Camera's view.  
  
Additional resources: [TransparencySortMode](TransparencySortMode.md) enum, [opaqueSortMode](Camera-opaqueSortMode.md).

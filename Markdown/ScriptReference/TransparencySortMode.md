---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TransparencySortMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TransparencySortMode.html"
source_sha256: 46b01a1630fc395c67a64c5efd7fb05671d1d57874af224c8449a2ae99e07c7d
---

# TransparencySortMode

enumeration

## Declaration

```csharp

```

### Description

Transparent object sorting mode of a [Camera](Camera.md).

By default, perspective cameras sort objects based on distance from camera position
to the object center; and orthographic cameras sort based on distance along the view direction.  
  
If you're making a 2D game with a perspective camera, you might want to use [TransparencySortMode.Orthographic](TransparencySortMode.Orthographic.md)
sort mode so that objects are sorted based on distance along the camera's view.  
  
Additional resources: [Camera.transparencySortMode](Camera-transparencySortMode.md).

### Properties

| Property | Description |
| --- | --- |
| [Default](TransparencySortMode.Default.md) | Default transparency sorting mode. |
| [Perspective](TransparencySortMode.Perspective.md) | Perspective transparency sorting mode. |
| [Orthographic](TransparencySortMode.Orthographic.md) | Orthographic transparency sorting mode. |
| [CustomAxis](TransparencySortMode.CustomAxis.md) | Sort objects based on distance along a custom axis. |

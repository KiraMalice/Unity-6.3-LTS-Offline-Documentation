---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera-orthographic.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera-orthographic.html"
source_sha256: 102e2d375b280537d4df86b14ed56f1eac7701e7061b85d3d3f4e05ac721d52c
---

# [Camera](Camera.md).orthographic

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public bool orthographic;
```

### Description

Is the camera orthographic (*true*) or perspective (*false*)?

When ortho is *true*, camera's viewing volume is defined by [orthographicSize](Camera-orthographicSize.md).  
When orthographic is *false*, camera's viewing volume is defined by [fieldOfView](Camera-fieldOfView.md).  
  
NOTE: Deferred rendering is not supported when using Orthographic projection. If the camera's projection mode is set to Orthographic, the camera will always use Forward rendering.  
  
Additional resources: [camera component](../Manual/class-Camera.md), [transparencySortMode](Camera-transparencySortMode.md).

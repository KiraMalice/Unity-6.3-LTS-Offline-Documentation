---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneView-size.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneView-size.html"
source_sha256: 053fa547d0dc071727ea771f88faae13ffcf24cb95d45112aaf41c0b9082415c
---

# [SceneView](SceneView.md).size

## Declaration

```csharp
public float size;
```

### Description

The size of the Scene view measured diagonally.

Use with [pivot](SceneView-pivot.md), [rotation](SceneView-rotation.md), and  [CameraSettings.fieldOfView](SceneView.CameraSettings-fieldOfView.md) to calculate camera transformation.
  
![](../../StaticFiles/ScriptRefImages/SceneViewSizeDiagram.png)
  
The image above shows the math used to calculate the actual field of view. Here BC = size, and you need to find AB. ACB is a right angle, and BAC is half the field of view. That creates the expression: sin(BAC) = BC/AB, and so AB = BC/sin(BAC).

---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDisplaySubsystem.MarkTransformLateLatched.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDisplaySubsystem.MarkTransformLateLatched.html"
source_sha256: 09221ebefddc73513141fd75fc8c46b9ff926205f55d73752bf6ebbc0bcf7d57
---

# [XRDisplaySubsystem](XR.XRDisplaySubsystem.md).MarkTransformLateLatched

## Declaration

```csharp
public void MarkTransformLateLatched(Transform transform,
XR.XRDisplaySubsystem.LateLatchNode nodeType);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transform | The transform of the GameObject to be late latched. |
| nodeType | The late latch node type to be associated with the transform. |

### Description

This marks a given GameObject's transform to be late latched in the next frame. Once marked for late latching, the GameObject transform and its descendants will be updated with the latest VR pose updates before rendering is submitted to the GPU.

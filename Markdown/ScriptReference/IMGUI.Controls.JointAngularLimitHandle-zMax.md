---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.JointAngularLimitHandle-zMax.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.JointAngularLimitHandle-zMax.html"
source_sha256: 19f156f3a5997b426085aab24a85f628ce0b45a8fbcfcce40c4d41a8a6efc940
---

# [JointAngularLimitHandle](IMGUI.Controls.JointAngularLimitHandle.md).zMax

## Declaration

```csharp
public float zMax;
```

### Description

Returns or specifies the maximum angular motion about the z-axis.

The value returned by this property depends on the current value of the [zMotion](IMGUI.Controls.JointAngularLimitHandle-zMotion.md) property. If it is [ConfigurableJointMotion.Locked](ConfigurableJointMotion.Locked.md), then it will always return 0. If it is [ConfigurableJointMotion.Free](ConfigurableJointMotion.Free.md), then it will always return the upper limit of [zRange](IMGUI.Controls.JointAngularLimitHandle-zRange.md). If it is [ConfigurableJointMotion.Limited](ConfigurableJointMotion.Limited.md), then it will be clamped between the upper limit of [zRange](IMGUI.Controls.JointAngularLimitHandle-zRange.md) and the current value of [zMin](IMGUI.Controls.JointAngularLimitHandle-zMin.md).  
  
Additional resources: [zMin](IMGUI.Controls.JointAngularLimitHandle-zMin.md), [zMotion](IMGUI.Controls.JointAngularLimitHandle-zMotion.md), [zRange](IMGUI.Controls.JointAngularLimitHandle-zRange.md).

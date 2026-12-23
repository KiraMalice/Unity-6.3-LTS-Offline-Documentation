---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.JointAngularLimitHandle-zMin.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.JointAngularLimitHandle-zMin.html"
source_sha256: 29bc4d782e769c4731be324f8ee69e19df88a768728f43ddecbfaa0e2d1caae3
---

# [JointAngularLimitHandle](IMGUI.Controls.JointAngularLimitHandle.md).zMin

## Declaration

```csharp
public float zMin;
```

### Description

Returns or specifies the minimum angular motion about the z-axis.

The value returned by this property depends on the current value of the [zMotion](IMGUI.Controls.JointAngularLimitHandle-zMotion.md) property. If it is [ConfigurableJointMotion.Locked](ConfigurableJointMotion.Locked.md), then it will always return 0. If it is [ConfigurableJointMotion.Free](ConfigurableJointMotion.Free.md), then it will always return the lower limit of [zRange](IMGUI.Controls.JointAngularLimitHandle-zRange.md). If it is [ConfigurableJointMotion.Limited](ConfigurableJointMotion.Limited.md), then it will be clamped between the lower limit of [zRange](IMGUI.Controls.JointAngularLimitHandle-zRange.md) and the current value of [zMax](IMGUI.Controls.JointAngularLimitHandle-zMax.md).  
  
Additional resources: [zMax](IMGUI.Controls.JointAngularLimitHandle-zMax.md), [zMotion](IMGUI.Controls.JointAngularLimitHandle-zMotion.md), [zRange](IMGUI.Controls.JointAngularLimitHandle-zRange.md).

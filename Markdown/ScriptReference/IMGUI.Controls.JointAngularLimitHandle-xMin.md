---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.JointAngularLimitHandle-xMin.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.JointAngularLimitHandle-xMin.html"
source_sha256: d27beb58a85f968146b1fcf8ceb9490d600a93512342c5cd3789c32807792d59
---

# [JointAngularLimitHandle](IMGUI.Controls.JointAngularLimitHandle.md).xMin

## Declaration

```csharp
public float xMin;
```

### Description

Returns or specifies the minimum angular motion about the x-axis.

The value returned by this property depends on the current value of the [xMotion](IMGUI.Controls.JointAngularLimitHandle-xMotion.md) property. If it is [ConfigurableJointMotion.Locked](ConfigurableJointMotion.Locked.md), then it will always return 0. If it is [ConfigurableJointMotion.Free](ConfigurableJointMotion.Free.md), then it will always return the lower limit of [xRange](IMGUI.Controls.JointAngularLimitHandle-xRange.md). If it is [ConfigurableJointMotion.Limited](ConfigurableJointMotion.Limited.md), then it will be clamped between the lower limit of [xRange](IMGUI.Controls.JointAngularLimitHandle-xRange.md) and the current value of [xMax](IMGUI.Controls.JointAngularLimitHandle-xMax.md).  
  
Additional resources: [xMax](IMGUI.Controls.JointAngularLimitHandle-xMax.md), [xMotion](IMGUI.Controls.JointAngularLimitHandle-xMotion.md), [xRange](IMGUI.Controls.JointAngularLimitHandle-xRange.md).

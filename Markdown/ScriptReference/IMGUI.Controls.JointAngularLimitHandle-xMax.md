---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.JointAngularLimitHandle-xMax.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.JointAngularLimitHandle-xMax.html"
source_sha256: abe1587169fda8c6d8024cc5ee52c158caeb46c12a67c725ed2972524b4c1a1b
---

# [JointAngularLimitHandle](IMGUI.Controls.JointAngularLimitHandle.md).xMax

## Declaration

```csharp
public float xMax;
```

### Description

Returns or specifies the maximum angular motion about the x-axis.

The value returned by this property depends on the current value of the [xMotion](IMGUI.Controls.JointAngularLimitHandle-xMotion.md) property. If it is [ConfigurableJointMotion.Locked](ConfigurableJointMotion.Locked.md), then it will always return 0. If it is [ConfigurableJointMotion.Free](ConfigurableJointMotion.Free.md), then it will always return the upper limit of [xRange](IMGUI.Controls.JointAngularLimitHandle-xRange.md). If it is [ConfigurableJointMotion.Limited](ConfigurableJointMotion.Limited.md), then it will be clamped between the upper limit of [xRange](IMGUI.Controls.JointAngularLimitHandle-xRange.md) and the current value of [xMin](IMGUI.Controls.JointAngularLimitHandle-xMin.md).  
  
Additional resources: [xMin](IMGUI.Controls.JointAngularLimitHandle-xMin.md), [xMotion](IMGUI.Controls.JointAngularLimitHandle-xMotion.md), [xRange](IMGUI.Controls.JointAngularLimitHandle-xRange.md).

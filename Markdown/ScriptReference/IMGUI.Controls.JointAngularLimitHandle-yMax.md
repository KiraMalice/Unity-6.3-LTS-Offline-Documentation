---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.JointAngularLimitHandle-yMax.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.JointAngularLimitHandle-yMax.html"
source_sha256: 23e88d959beb6a31cdab374aeb6c2d247993b13bbbabcd1fbfa9a7d4870a14a6
---

# [JointAngularLimitHandle](IMGUI.Controls.JointAngularLimitHandle.md).yMax

## Declaration

```csharp
public float yMax;
```

### Description

Returns or specifies the maximum angular motion about the y-axis.

The value returned by this property depends on the current value of the [yMotion](IMGUI.Controls.JointAngularLimitHandle-yMotion.md) property. If it is [ConfigurableJointMotion.Locked](ConfigurableJointMotion.Locked.md), then it will always return 0. If it is [ConfigurableJointMotion.Free](ConfigurableJointMotion.Free.md), then it will always return the upper limit of [yRange](IMGUI.Controls.JointAngularLimitHandle-yRange.md). If it is [ConfigurableJointMotion.Limited](ConfigurableJointMotion.Limited.md), then it will be clamped between the upper limit of [yRange](IMGUI.Controls.JointAngularLimitHandle-yRange.md) and the current value of [yMin](IMGUI.Controls.JointAngularLimitHandle-yMin.md).  
  
Additional resources: [yMin](IMGUI.Controls.JointAngularLimitHandle-yMin.md), [yMotion](IMGUI.Controls.JointAngularLimitHandle-yMotion.md), [yRange](IMGUI.Controls.JointAngularLimitHandle-yRange.md).

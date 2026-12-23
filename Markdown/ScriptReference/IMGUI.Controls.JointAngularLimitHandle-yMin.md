---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.JointAngularLimitHandle-yMin.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.JointAngularLimitHandle-yMin.html"
source_sha256: 56340e0c1859cc820d338e474df6dbe76936a3988f5837fd6c18233a254fcc52
---

# [JointAngularLimitHandle](IMGUI.Controls.JointAngularLimitHandle.md).yMin

## Declaration

```csharp
public float yMin;
```

### Description

Returns or specifies the minimum angular motion about the y-axis.

The value returned by this property depends on the current value of the [yMotion](IMGUI.Controls.JointAngularLimitHandle-yMotion.md) property. If it is [ConfigurableJointMotion.Locked](ConfigurableJointMotion.Locked.md), then it will always return 0. If it is [ConfigurableJointMotion.Free](ConfigurableJointMotion.Free.md), then it will always return the lower limit of [yRange](IMGUI.Controls.JointAngularLimitHandle-yRange.md). If it is [ConfigurableJointMotion.Limited](ConfigurableJointMotion.Limited.md), then it will be clamped between the lower limit of [yRange](IMGUI.Controls.JointAngularLimitHandle-yRange.md) and the current value of [yMax](IMGUI.Controls.JointAngularLimitHandle-yMax.md).  
  
Additional resources: [yMax](IMGUI.Controls.JointAngularLimitHandle-yMax.md), [yMotion](IMGUI.Controls.JointAngularLimitHandle-yMotion.md), [yRange](IMGUI.Controls.JointAngularLimitHandle-yRange.md).

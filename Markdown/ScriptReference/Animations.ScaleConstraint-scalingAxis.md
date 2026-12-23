---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.ScaleConstraint-scalingAxis.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.ScaleConstraint-scalingAxis.html"
source_sha256: 00d728f2b11b05989950e44b43d317645682583e260b2359ccfc70e176414552
---

# [ScaleConstraint](Animations.ScaleConstraint.md).scalingAxis

## Declaration

```csharp
public Animations.Axis scalingAxis;
```

### Description

The axes affected by the ScaleConstraint.

Use this property to restrict the effect of the constraint on a particular axis.

```csharp
using UnityEngine.Animations;

public class ConstraintAxis
{
    public void ConstrainOnlyOnXY(ScaleConstraint component)
    {
        component.scalingAxis = Axis.X | Axis.Y;
    }
}
```

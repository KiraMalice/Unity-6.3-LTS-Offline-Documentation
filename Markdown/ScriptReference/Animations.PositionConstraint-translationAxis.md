---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.PositionConstraint-translationAxis.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.PositionConstraint-translationAxis.html"
source_sha256: 3157a94c0a2607b8846fc099f95783cc7d411cdd47a12ca8e1de411ac8e54e37
---

# [PositionConstraint](Animations.PositionConstraint.md).translationAxis

## Declaration

```csharp
public Animations.Axis translationAxis;
```

### Description

The axes affected by the PositionConstraint.

Use this property to restrict the effect of the constraint on a particular axis.

```csharp
using UnityEngine.Animations;

public class ConstraintAxis
{
    public void ConstrainOnlyOnXY(PositionConstraint component)
    {
        component.translationAxis = Axis.X | Axis.Y;
    }
}
```

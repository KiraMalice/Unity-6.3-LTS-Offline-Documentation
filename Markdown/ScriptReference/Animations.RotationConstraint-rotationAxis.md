---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.RotationConstraint-rotationAxis.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.RotationConstraint-rotationAxis.html"
source_sha256: 5af41c9e43469b2b4a6084f8ddc615df217d4efed5d696aad1a79d8e6f4f9d18
---

# [RotationConstraint](Animations.RotationConstraint.md).rotationAxis

## Declaration

```csharp
public Animations.Axis rotationAxis;
```

### Description

The axes affected by the RotationConstraint.

Use this property to restrict the effect of the constraint on a particular axis.

```csharp
using UnityEngine.Animations;

public class ConstraintAxis
{
    public void ConstrainOnlyOnXY(RotationConstraint component)
    {
        component.rotationAxis = Axis.X | Axis.Y;
    }
}
```

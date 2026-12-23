---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AimConstraint-rotationAxis.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AimConstraint-rotationAxis.html"
source_sha256: 132ae0d2a3655297fda3a43135638d049211ee73704587b39d776faef0a6d655
---

# [AimConstraint](Animations.AimConstraint.md).rotationAxis

## Declaration

```csharp
public Animations.Axis rotationAxis;
```

### Description

The axes affected by the AimConstraint.

Use this property to restrict the effect of the constraint on a particular axis.

```csharp
using UnityEngine.Animations;

public class ConstraintAxis
{
    public void ConstrainOnlyOnXY(AimConstraint component)
    {
        component.rotationAxis = Axis.X | Axis.Y;
    }
}
```

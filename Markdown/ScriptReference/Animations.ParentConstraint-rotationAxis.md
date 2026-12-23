---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.ParentConstraint-rotationAxis.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.ParentConstraint-rotationAxis.html"
source_sha256: f3b845e3d33526642716f9654aeef6cdf1242c6a5c333ccad57633a7eb62332a
---

# [ParentConstraint](Animations.ParentConstraint.md).rotationAxis

## Declaration

```csharp
public Animations.Axis rotationAxis;
```

### Description

The rotation axes affected by the ParentConstraint.

Use this property to restrict the rotation of the constrained object on a particular axis.

```csharp
using UnityEngine.Animations;

public class ConstraintAxis
{
    public void ConstrainOnlyOnXY(ParentConstraint component)
    {
        component.rotationAxis = Axis.X | Axis.Y;
    }
}
```

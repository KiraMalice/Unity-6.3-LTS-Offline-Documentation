---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.ParentConstraint-translationAxis.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.ParentConstraint-translationAxis.html"
source_sha256: c128d6424683b813bd04b28c9bf2760445c6f540bea98010f9f29ddbdda73d6a
---

# [ParentConstraint](Animations.ParentConstraint.md).translationAxis

## Declaration

```csharp
public Animations.Axis translationAxis;
```

### Description

The translation axes affected by the ParentConstraint.

Use this property to restrict the translation of the constrained object on a particular axis.

```csharp
using UnityEngine.Animations;

public class ConstraintAxis
{
    public void ConstrainOnlyOnXY(ParentConstraint component)
    {
        component.translationAxis = Axis.X | Axis.Y;
    }
}
```

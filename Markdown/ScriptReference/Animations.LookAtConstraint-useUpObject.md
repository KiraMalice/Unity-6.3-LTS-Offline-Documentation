---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.LookAtConstraint-useUpObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.LookAtConstraint-useUpObject.html"
source_sha256: 2c42dc9718266c178607f5d0649a3f1e762ec0beaab099686ecf7eb326951b15
---

# [LookAtConstraint](Animations.LookAtConstraint.md).useUpObject

## Declaration

```csharp
public bool useUpObject;
```

### Description

Determines how the up vector is calculated.

When set to true, the constraint uses [LookAtConstraint.worldUpObject](Animations.LookAtConstraint-worldUpObject.md) to calculate the up vector.
When set to false, the constraint uses the world's Y axis rotated by [LookAtConstraint.roll](Animations.LookAtConstraint-roll.md) as the up vector.

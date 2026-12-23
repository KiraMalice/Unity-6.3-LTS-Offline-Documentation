---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.ConstraintSource.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.ConstraintSource.html"
source_sha256: 731a7b3690782856f3be2a190e3892a0589de9f284ebb8dabe1d0f515f2938c2
---

# ConstraintSource

struct in
UnityEngine.Animations

/

Implemented in:[UnityEngine.AnimationModule](UnityEngine.AnimationModule.md)

## Declaration

```csharp

```

### Description

Represents a weighted position that can be used in a constraint.

Use this struct to provide a weighted position to a constraint that implements the [IConstraint](Animations.IConstraint.md) interface.
You can use many constraint sources in a constraint. To adjust the effect these sources have on the constraint, set the [weight](Animations.ConstraintSource-weight.md) parameter.  
  
Additional resources: [IConstraint](Animations.IConstraint.md) [PositionConstraint](Animations.PositionConstraint.md) [RotationConstraint](Animations.RotationConstraint.md) [ScaleConstraint](Animations.ScaleConstraint.md) [AimConstraint](Animations.AimConstraint.md) [ParentConstraint](Animations.ParentConstraint.md)

```csharp
using UnityEngine;
using UnityEngine.Animations;

// The example creates a new MonoBehaviour that is used alongside a ParentConstraint component.
// At runtime, the component adds two sources to the parent constraint and uses the property
// 'switchSource' to dynamically switch from one to the other.
[RequireComponent(typeof(ParentConstraint))]
public class ConstraintSourceSwitcher : MonoBehaviour
{
    private ParentConstraint m_ParentConstraint;

    public Transform source1;
    public Transform source2;

    public bool switchSource;

    void OnEnable()
    {
        m_ParentConstraint = GetComponent<ParentConstraint>();
        m_ParentConstraint.AddSource(new ConstraintSource { sourceTransform = source1});
        m_ParentConstraint.AddSource(new ConstraintSource { sourceTransform = source2});
    }

    public void Update()
    {
        m_ParentConstraint.SetSource(0, new ConstraintSource
        {
            sourceTransform = source1,
            weight = switchSource ? 0f : 1f
        });
        m_ParentConstraint.SetSource(1, new ConstraintSource
        {
            sourceTransform = source2,
            weight = switchSource ? 1f : 0f
        });
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [sourceTransform](Animations.ConstraintSource-sourceTransform.md) | The transform component of the source object. |
| [weight](Animations.ConstraintSource-weight.md) | The weight of the source in the evaluation of the constraint. |

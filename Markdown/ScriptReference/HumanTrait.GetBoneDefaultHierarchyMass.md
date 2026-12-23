---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HumanTrait.GetBoneDefaultHierarchyMass.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HumanTrait.GetBoneDefaultHierarchyMass.html"
source_sha256: 410b8de51b1ca2760fb440d2233e8d04637df3294d5da4003f7d4468f8dcd7ad
---

# [HumanTrait](HumanTrait.md).GetBoneDefaultHierarchyMass

## Declaration

```csharp
public static float GetBoneDefaultHierarchyMass(int i);
```

### Parameters

| Parameter | Description |
| --- | --- |
| i | The humanoid bone index. |

### Returns

**float**
The bone hierarchy mass.

### Description

Gets the bone hierarchy mass.

The default bone mass is used to compute the mass center. The default bone mass is an approximation based on the weight of a human with normal proportions.
Additional resources: [Animator.bodyPosition](Animator-bodyPosition.md) [AnimationHumanStream.bodyPosition](Animations.AnimationHumanStream-bodyPosition.md) [AnimationHumanStream.bodyLocalPosition](Animations.AnimationHumanStream-bodyLocalPosition.md).

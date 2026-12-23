---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HumanTrait.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HumanTrait.html"
source_sha256: 2bf97d76f6c5bdec837bac910f630b8b7dda1fbaa6c37c89020df6cc43ef88bb
---

# HumanTrait

class in
UnityEngine

/

Implemented in:[UnityEngine.AnimationModule](UnityEngine.AnimationModule.md)

## Declaration

```csharp

```

### Description

Details of all the human bone and muscle types defined by Mecanim.

### Static Properties

| Property | Description |
| --- | --- |
| [BoneCount](HumanTrait.BoneCount.md) | The number of human bone types defined by Mecanim. |
| [BoneName](HumanTrait.BoneName.md) | Array of the names of all human bone types defined by Mecanim. |
| [MuscleCount](HumanTrait.MuscleCount.md) | The number of human muscle types defined by Mecanim. |
| [MuscleName](HumanTrait.MuscleName.md) | Array of the names of all human muscle types defined by Mecanim. |
| [RequiredBoneCount](HumanTrait.RequiredBoneCount.md) | The number of bone types that are required by Mecanim for any human model. |

### Static Methods

| Method | Description |
| --- | --- |
| [BoneFromMuscle](HumanTrait.BoneFromMuscle.md) | Return the bone to which a particular muscle is connected. |
| [GetBoneDefaultHierarchyMass](HumanTrait.GetBoneDefaultHierarchyMass.md) | Gets the bone hierarchy mass. |
| [GetMuscleDefaultMax](HumanTrait.GetMuscleDefaultMax.md) | Get the default maximum value of rotation for a muscle in degrees. |
| [GetMuscleDefaultMin](HumanTrait.GetMuscleDefaultMin.md) | Get the default minimum value of rotation for a muscle in degrees. |
| [GetParentBone](HumanTrait.GetParentBone.md) | Returns parent humanoid bone index of a bone. |
| [MuscleFromBone](HumanTrait.MuscleFromBone.md) | Obtain the muscle index for a particular bone index and "degree of freedom". |
| [RequiredBone](HumanTrait.RequiredBone.md) | Is the bone a member of the minimal set of bones that Mecanim requires for a human model? |

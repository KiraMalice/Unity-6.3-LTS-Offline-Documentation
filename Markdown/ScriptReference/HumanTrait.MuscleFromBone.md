---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HumanTrait.MuscleFromBone.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HumanTrait.MuscleFromBone.html"
source_sha256: 138313b67ee09dc99d28e9255bc3bec4a02bf8d0418f79e49fab773d89ecc69c
---

# [HumanTrait](HumanTrait.md).MuscleFromBone

## Declaration

```csharp
public static int MuscleFromBone(int i,
int dofIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| i | Bone index. |
| dofIndex | Number representing a "degree of freedom": 0 for X-Axis, 1 for Y-Axis, 2 for Z-Axis. |

### Description

Obtain the muscle index for a particular bone index and "degree of freedom".

The indexing order of the bones is the same as that of the [BoneName](HumanTrait.BoneName.md) array.  
  
Additional resources: [HumanTrait.BoneName](HumanTrait.BoneName.md), [HumanTrait.BoneCount](HumanTrait.BoneCount.md), [HumanTrait.MuscleName](HumanTrait.MuscleName.md), [HumanTrait.MuscleCount](HumanTrait.MuscleCount.md).

---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HumanTrait.BoneFromMuscle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HumanTrait.BoneFromMuscle.html"
source_sha256: c4eb20debc2671e0e5eba6419b14cfdc6f4a76559adc398395af97c93500bea4
---

# [HumanTrait](HumanTrait.md).BoneFromMuscle

## Declaration

```csharp
public static int BoneFromMuscle(int i);
```

### Parameters

| Parameter | Description |
| --- | --- |
| i | Muscle index. |

### Description

Return the bone to which a particular muscle is connected.

The bone and muscle indices used by this function are the same as those of the [BoneName](HumanTrait.BoneName.md) and [MuscleName](HumanTrait.MuscleName.md) arrays respectively.

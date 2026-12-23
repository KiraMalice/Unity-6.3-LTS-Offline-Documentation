---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HumanDescription-human.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HumanDescription-human.html"
source_sha256: 80784696cc41e8136a6786b8806090ef469dc4cc96e257f17a3dfbc4705908c4
---

# [HumanDescription](HumanDescription.md).human

## Declaration

```csharp
public HumanBone[] human;
```

### Description

Mapping between Mecanim bone names and bone names in the rig.

Each item in the array is a HumanBone object that contains a Mecanim avatar bone name, a bone name in the model (to which the Mecanim bone is mapped) and a "muscle" that specifies the bone's limits of motion. The bones can be listed in any order but there are a certain number of bones that Mecanim requires you to define; use [HumanTrait.RequiredBone](HumanTrait.RequiredBone.md) to get a list of all required bones.  
  
Additional resources: [HumanBone](HumanBone.md), [HumanTrait.BoneName](HumanTrait.BoneName.md), [HumanTrait.RequiredBone](HumanTrait.RequiredBone.md).

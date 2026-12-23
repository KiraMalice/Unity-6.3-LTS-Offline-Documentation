---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.Bone.TryGetChildBones.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.Bone.TryGetChildBones.html"
source_sha256: e77510fdcab46cbb9592306f39056fd6a1e5b9a2d1f0cdec9ecd0ab60a8cd4b6
---

# [Bone](XR.Bone.md).TryGetChildBones

## Declaration

```csharp
public bool TryGetChildBones(List<Bone> childBones);
```

### Parameters

| Parameter | Description |
| --- | --- |
| childBones | A list of bones that will be filled out with the children bones of this bone. |

### Returns

**bool**
true if bone can be queried for child bones; otherwise false.

### Description

Get the child bones of this bone.

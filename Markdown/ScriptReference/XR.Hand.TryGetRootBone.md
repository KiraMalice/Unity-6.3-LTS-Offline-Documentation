---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.Hand.TryGetRootBone.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.Hand.TryGetRootBone.html"
source_sha256: a0d3017891055b374fd915cd8db92ed72e5f43f8db60ca81e70e854c086e183d
---

# [Hand](XR.Hand.md).TryGetRootBone

## Declaration

```csharp
public bool TryGetRootBone(out XR.Bone boneOut);
```

### Parameters

| Parameter | Description |
| --- | --- |
| boneOut | A Bone struct to receive the root bone. |

### Returns

**bool**
true if hand can be queried for the root bone; otherwise false.

### Description

Gets the root bone for this hand.

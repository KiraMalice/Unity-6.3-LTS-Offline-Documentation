---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.Hand.TryGetFingerBones.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.Hand.TryGetFingerBones.html"
source_sha256: 6006e2e150836a6fa28a7abc5646b908b50686101af05c2b64f9f8ecd58a65cd
---

# [Hand](XR.Hand.md).TryGetFingerBones

## Declaration

```csharp
public bool TryGetFingerBones(XR.HandFinger finger,
List<Bone> bonesOut);
```

### Parameters

| Parameter | Description |
| --- | --- |
| finger | HandFinger enum value for this finger. |
| bonesOut | A list of bones that will be filled out for this finger. |

### Returns

**bool**
true if hand can be queried for this finger; otherwise false.

### Description

Gets a list of the finger bones for a finger on this hand.

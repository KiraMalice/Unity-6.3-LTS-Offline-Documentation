---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModifiableContactPair.GetMaxImpulse.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModifiableContactPair.GetMaxImpulse.html"
source_sha256: 1c43f3cd3f838bacc509311f55e79d6886e7f4b4df7bb1f5177eba518f0e6e8c
---

# [ModifiableContactPair](ModifiableContactPair.md).GetMaxImpulse

## Declaration

```csharp
public float GetMaxImpulse(int i);
```

### Parameters

| Parameter | Description |
| --- | --- |
| i | Index of the contact point. |

### Returns

**float**
The maximum impulse that can be applied.

### Description

Get the maximum impulse that the solver can apply at a particular contact point in this contact pair.

Note that setting zero maximum impulse will be the same as disabling the contact point.

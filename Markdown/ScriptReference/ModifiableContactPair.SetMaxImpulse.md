---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModifiableContactPair.SetMaxImpulse.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModifiableContactPair.SetMaxImpulse.html"
source_sha256: 9ad56b8a3df30847e7350cbdfe58b8ae5f850bbf6cce2ecb721b6c032be5a6b4
---

# [ModifiableContactPair](ModifiableContactPair.md).SetMaxImpulse

## Declaration

```csharp
public void SetMaxImpulse(int i,
float value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| i | Index of the contact point. |
| value | The maximum impulse that can be applied. |

### Description

Set the maximum impulse that the solver can apply at a particular contact point in this contact pair.

Note that setting zero maximum impulse will be the same as disabling the contact point.

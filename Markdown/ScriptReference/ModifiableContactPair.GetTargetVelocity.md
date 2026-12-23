---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModifiableContactPair.GetTargetVelocity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModifiableContactPair.GetTargetVelocity.html"
source_sha256: 32a8b9861a6c71a8e661c7fd8ba87e582fcd9a342027b1c0536f319c5b91eaf8
---

# [ModifiableContactPair](ModifiableContactPair.md).GetTargetVelocity

## Declaration

```csharp
public Vector3 GetTargetVelocity(int i);
```

### Parameters

| Parameter | Description |
| --- | --- |
| i | Index of the contact point. |

### Returns

**Vector3**
The target velocity at a contact point.

### Description

Get the target velocity the solver should aim reaching at a particular contact point in this contact pair.

---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModifiableContactPair.GetStaticFriction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModifiableContactPair.GetStaticFriction.html"
source_sha256: 85e831a6cd7f51d49cff4a6b3e694fe08a021f0bab13d5285338ffdd88154353
---

# [ModifiableContactPair](ModifiableContactPair.md).GetStaticFriction

## Declaration

```csharp
public float GetStaticFriction(int i);
```

### Parameters

| Parameter | Description |
| --- | --- |
| i | Index of the contact point. |

### Returns

**float**
The static friction coefficient at a contact point.

### Description

Get the static friction coefficient at a particular point of the contact pair.

Normally, the static friction coefficient is between 0 and 1.

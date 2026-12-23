---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModifiableContactPair.IgnoreContact.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModifiableContactPair.IgnoreContact.html"
source_sha256: 123a0fef0c0ec04d66f3987ce10ef56ddea341d5206b314da17e01fb4bb27bed
---

# [ModifiableContactPair](ModifiableContactPair.md).IgnoreContact

## Declaration

```csharp
public void IgnoreContact(int i);
```

### Parameters

| Parameter | Description |
| --- | --- |
| i | Index of the contact point. |

### Description

Ignore the specified contact point in this contact pair.

Note that this is the same as setting the maximum impulse to be applied at this contact point to zero.

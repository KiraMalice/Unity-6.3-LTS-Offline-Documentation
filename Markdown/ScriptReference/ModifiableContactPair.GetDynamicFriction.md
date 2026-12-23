---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModifiableContactPair.GetDynamicFriction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModifiableContactPair.GetDynamicFriction.html"
source_sha256: e6dc710268bdeed08d6c973d5eb7bb6d5a7da71ff64cbecf7f98c6e8ea9667a3
---

# [ModifiableContactPair](ModifiableContactPair.md).GetDynamicFriction

## Declaration

```csharp
public float GetDynamicFriction(int i);
```

### Parameters

| Parameter | Description |
| --- | --- |
| i | Index of the contact point. |

### Returns

**float**
Dynamic friction coefficient.

### Description

Get the value of the dynamic friction for a specified contact point in this contact pair.

Dynamic friction slows down bodies that are sliding over other bodies.  
  
Normally, it is between 0 and 1.

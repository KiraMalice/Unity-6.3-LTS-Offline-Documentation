---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModifiableContactPair.GetBounciness.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModifiableContactPair.GetBounciness.html"
source_sha256: ca0db639aa26c6f6b1a7245ca4d4689749d01e7fd7c79678f94f24d9a8e5c6b1
---

# [ModifiableContactPair](ModifiableContactPair.md).GetBounciness

## Declaration

```csharp
public float GetBounciness(int i);
```

### Parameters

| Parameter | Description |
| --- | --- |
| i | Index of the contact point. |

### Returns

**float**
Bounciness value for the specified contact point.

### Description

Get the restitution value for the specified contact point in this contact pair.

Restitution value specifies how bouncy the surfaces at the specified contact point are.  
  
Bounciness of 0 means absolutely not bouncy at all (all the kinetic energy is lost at contact). A value of 1 means all the kinetic energy (and then some due to computational errors) will be conserved. Because of that, normally, bounciness is somewhere in between 0 and 1.

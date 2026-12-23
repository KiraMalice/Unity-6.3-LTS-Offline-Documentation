---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModifiableContactPair.GetSeparation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModifiableContactPair.GetSeparation.html"
source_sha256: b859858ae2e98e0402a658c4836a69f8a90bdcfec06aa880f49db99b5dd2238e
---

# [ModifiableContactPair](ModifiableContactPair.md).GetSeparation

## Declaration

```csharp
public float GetSeparation(int i);
```

### Parameters

| Parameter | Description |
| --- | --- |
| i | Index of the contact point. |

### Returns

**float**
The separation at a contact point.

### Description

Get the separation value at a particular contact point in this contact pair.

Separation shows the distance between the colliders at this contact point. Negative means the colliders overlap each other. Positive means the colliders are still separated.  
  
Note that the physics engine starts generating contact pairs when the distance between is lower than the sum of their respective [Collider.contactOffset](Collider-contactOffset.md).

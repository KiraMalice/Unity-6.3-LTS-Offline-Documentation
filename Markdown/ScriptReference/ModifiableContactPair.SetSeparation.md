---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModifiableContactPair.SetSeparation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModifiableContactPair.SetSeparation.html"
source_sha256: 899f50b0c458a3deaef5c9b58105da4deaed733d544a08ff8f584aa545cf3e4b
---

# [ModifiableContactPair](ModifiableContactPair.md).SetSeparation

## Declaration

```csharp
public void SetSeparation(int i,
float separation);
```

### Parameters

| Parameter | Description |
| --- | --- |
| i | Index of the contact point. |
| separation | The separation at a contact point. |

### Description

Set the separation value at a particular contact point in this contact pair.

Separation shows the distance between the colliders at this contact point. Negative means the colliders overlap each other. Positive means the colliders are still separated.  
  
Note that the physics engine starts generating contact pairs when the distance between is lower than the sum of their respective [Collider.contactOffset](Collider-contactOffset.md).

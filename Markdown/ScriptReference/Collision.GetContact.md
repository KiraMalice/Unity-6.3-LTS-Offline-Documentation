---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collision.GetContact.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collision.GetContact.html"
source_sha256: b3351b7dcab2814cfaddeebcc359646344a73601e2b68da4eecf1c5fa796e64b
---

# [Collision](Collision.md).GetContact

## Declaration

```csharp
public ContactPoint GetContact(int index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The index of the contact to retrieve. |

### Returns

**ContactPoint**
The contact at the specified `index`.

### Description

Gets the contact point at the specified `index`.

You can retrieve individual contacts for this collision by `index`. You can use [contactCount](Collision-contactCount.md) to determine how many contacts are available.  
  
Additional resources: [contactCount](Collision-contactCount.md) and [GetContacts](Collision.GetContacts.md).

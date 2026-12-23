---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collision2D.GetContact.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collision2D.GetContact.html"
source_sha256: c96cc8634efb82055531828506c0110162869e6faa885d9e0f4c1c214f6457e4
---

# [Collision2D](Collision2D.md).GetContact

## Declaration

```csharp
public ContactPoint2D GetContact(int index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The index of the contact to retrieve. |

### Returns

**ContactPoint2D**
The contact at the specified `index`.

### Description

Gets the contact point at the specified `index`.

You can retrieve individual contacts for this collision by `index`. You can use [contactCount](Collision2D-contactCount.md) to determine how many contacts are available.  
  
Additional resources: [contactCount](Collision2D-contactCount.md) and [GetContacts](Collision2D.GetContacts.md).

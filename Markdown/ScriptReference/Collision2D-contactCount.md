---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collision2D-contactCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collision2D-contactCount.html"
source_sha256: 388fe2708c5b32ac6113b69ee2e998a63eac726934f023f71d6961f9dc7804f5
---

# [Collision2D](Collision2D.md).contactCount

## Declaration

```csharp
public int contactCount;
```

### Description

Gets the number of contacts for this collision.

A collision can involve multiple contact points. This property allows you to determine how many are involved. You can use this value when retrieving contacts using [GetContact](Collision2D.GetContact.md) or [GetContacts](Collision2D.GetContacts.md).

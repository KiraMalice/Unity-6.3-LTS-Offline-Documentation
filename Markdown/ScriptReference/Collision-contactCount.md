---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collision-contactCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collision-contactCount.html"
source_sha256: d43a28ce75a08e83025d9d4fff353e6ca30e7cf4c64f41ade7247cf1c047f27e
---

# [Collision](Collision.md).contactCount

## Declaration

```csharp
public int contactCount;
```

### Description

Gets the number of contacts for this collision.

A collision can involve multiple contact points. This property allows you to determine how many are involved. You can use this value when retrieving contacts using [GetContact](Collision.GetContact.md) or [GetContacts](Collision.GetContacts.md).

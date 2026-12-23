---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Identifiers.Identifiers-userId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Identifiers.Identifiers-userId.html"
source_sha256: c209d767ad8e1634262e1a88de3c2cb66933f9972e91435fa5e711d7661fa69c
---

# [Identifiers](Identifiers.Identifiers.md).userId

## Declaration

```csharp
public static string userId;
```

### Description

Gets or sets a user identifier supplied by the developer, typically the player's id in a third-party identity provider.

The value persists across game sessions. Values longer than 1024 characters are rejected with ArgumentOutOfRangeException.

---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WSA.Tile.Exists.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WSA.Tile.Exists.html"
source_sha256: c2ab9db3970d5efc4981aa814fd59b22b2e3453119bf3d36740a73fe54499939
---

# [Tile](WSA.Tile.md).Exists

## Declaration

```csharp
public static bool Exists(string tileId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| tileId | An identifier for secondary tile. |

### Description

Whether secondary tile is pinned to start screen.

When hasUserConsent is `true`, this property determines, whether tile is present on start screen.
Always true for the main tile.

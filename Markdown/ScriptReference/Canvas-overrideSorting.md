---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Canvas-overrideSorting.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Canvas-overrideSorting.html"
source_sha256: 6b2b59230c82527025cc41df8dba299831194369f2b3aa6328f326533cee57c3
---

# [Canvas](Canvas.md).overrideSorting

## Declaration

```csharp
public bool overrideSorting;
```

### Description

Allows for nested canvases to override the [Canvas.sortingOrder](Canvas-sortingOrder.md) from parent canvases.

If set, nested canvases can ignore the parent draw order, and either draw on top of or below the parent draw order.

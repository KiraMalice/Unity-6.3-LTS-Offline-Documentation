---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchExpression.IsTrue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchExpression.IsTrue.html"
source_sha256: a125f8602c930ff3feb2aa61f1817c08cae707e312c26992dcb95ae29f7a5091
---

# [SearchExpression](Search.SearchExpression.md).IsTrue

## Declaration

```csharp
public static bool IsTrue(Search.SearchItem item);
```

### Parameters

| Parameter | Description |
| --- | --- |
| item | SearchItem to test. |

### Returns

**bool**
Returns true if the value of the SearchItem is truish.

### Description

Check if the internal value of a [SearchItem](Search.SearchItem.md) is truish. It means the value is not 0, not null, not "" and not false.

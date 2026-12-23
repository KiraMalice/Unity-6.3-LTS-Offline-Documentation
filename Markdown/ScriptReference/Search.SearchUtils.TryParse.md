---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchUtils.TryParse.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchUtils.TryParse.html"
source_sha256: d2f9bf7a0ec0987809f683e949751b41a9c5199c5cda71c3ed44d93f301767d6
---

# [SearchUtils](Search.SearchUtils.md).TryParse

## Declaration

```csharp
public static bool TryParse(string expression,
out T result);
```

### Parameters

| Parameter | Description |
| --- | --- |
| expression | Expression to be parsed. |
| result | Type of the numeric value. |

### Returns

**bool**
Returns true if the parsing succeed.

### Description

Try to parse an expression into a number.

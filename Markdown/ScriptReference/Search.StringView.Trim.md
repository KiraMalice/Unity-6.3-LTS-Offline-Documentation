---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.StringView.Trim.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.StringView.Trim.html"
source_sha256: fee436ba46a7644d93128bcb47a00dfa7d8aa2b73e1409c132f4c7830755a904
---

# [StringView](Search.StringView.md).Trim

## Declaration

```csharp
public stringView Trim(params char[] chrs);
```

### Parameters

| Parameter | Description |
| --- | --- |
| chrs | A set of characters to remove. |

### Returns

**stringView**
A new [StringView](Search.StringView.md).

### Description

Returns a new [StringView](Search.StringView.md) in which all leading and trailing occurrences of a set of specified characters from the current [StringView](Search.StringView.md) are removed.

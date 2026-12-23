---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchUtils.SplitEntryComponents.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchUtils.SplitEntryComponents.html"
source_sha256: b602816dc89a33bfe0571aaf5b1cdfdec0954ba18de9e871b36aeb80296e1171
---

# [SearchUtils](Search.SearchUtils.md).SplitEntryComponents

## Declaration

```csharp
public static IEnumerable<string> SplitEntryComponents(string entry,
char[] entrySeparators);
```

### Parameters

| Parameter | Description |
| --- | --- |
| entry | Entry to split. |
| entrySeparators | List of separators that indicate split points. |

### Returns

**IEnumerable<string>**
Returns list of tokens in lowercase.

### Description

Split an entry according to a specified list of separators.

See [SearchUtils.SplitFileEntryComponents](Search.SearchUtils.SplitFileEntryComponents.md) for more info.

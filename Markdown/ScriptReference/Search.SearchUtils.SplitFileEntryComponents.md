---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchUtils.SplitFileEntryComponents.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchUtils.SplitFileEntryComponents.html"
source_sha256: 53e587a2a7e099f02430c46df08c604e23a22bf99c735e5846da4758c06b317d
---

# [SearchUtils](Search.SearchUtils.md).SplitFileEntryComponents

## Declaration

```csharp
public static IEnumerable<string> SplitFileEntryComponents(string path,
ref char[] entrySeparators);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | Path to tokenize. |
| entrySeparators | Entry separators used to tokenize the path. |

### Returns

**IEnumerable<string>**
Returns list of tokens and variations in lowercase.

### Description

Split a file entry according to a list of separators and find all the variations on the entry name.

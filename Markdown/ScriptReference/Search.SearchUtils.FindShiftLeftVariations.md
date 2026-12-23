---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchUtils.FindShiftLeftVariations.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchUtils.FindShiftLeftVariations.html"
source_sha256: b5901dbb349bd1b9be414ebea9cb324e8c6d19deae67c3d99334214deaf4a33a
---

# [SearchUtils](Search.SearchUtils.md).FindShiftLeftVariations

## Declaration

```csharp
public static string[] FindShiftLeftVariations(string word);
```

### Parameters

| Parameter | Description |
| --- | --- |
| word | Word to extract variations from. |

### Returns

**string[]**
List of variations for a word.

### Description

Extract all variations on a word. As an example: the word hello would have the following variations: h, he, hel, hell, hello.

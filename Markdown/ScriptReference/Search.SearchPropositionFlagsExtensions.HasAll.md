---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchPropositionFlagsExtensions.HasAll.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchPropositionFlagsExtensions.HasAll.html"
source_sha256: d198968a45e3f08ad572276c3443f03f37c3b1905a083f7d8180a6457f6dd29c
---

# [SearchPropositionFlagsExtensions](Search.SearchPropositionFlagsExtensions.md).HasAll

## Declaration

```csharp
public static bool HasAll(Search.SearchPropositionFlags flags,
Search.SearchPropositionFlags all);
```

### Parameters

| Parameter | Description |
| --- | --- |
| flags | Flags to be checked. |
| all | Flags should contains all these value. |

### Returns

**bool**
Returns true if flags contains all flags.

### Description

Checks if a [SearchPropositionFlags](Search.SearchPropositionFlags.md) contains a set of flags.

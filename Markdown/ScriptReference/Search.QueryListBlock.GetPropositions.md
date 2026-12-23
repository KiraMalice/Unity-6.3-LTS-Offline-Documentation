---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.QueryListBlock.GetPropositions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.QueryListBlock.GetPropositions.html"
source_sha256: 36d13182c77a9d35ff4988a96155b80d47c65481dc28090bf0a87a93f5380b19
---

# [QueryListBlock](Search.QueryListBlock.md).GetPropositions

## Declaration

```csharp
public IEnumerable<SearchProposition> GetPropositions(Search.SearchPropositionFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| flags | Flags that can be used to know which type of proposition to yield. |

### Returns

**IEnumerable<SearchProposition>**
Propositions.

### Description

Returns propositions when the list block is clicked.

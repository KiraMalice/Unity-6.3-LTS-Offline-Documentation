---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Content.BuildUsageTagSet.FilterToSubset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Content.BuildUsageTagSet.FilterToSubset.html"
source_sha256: 2a6a128b6e95b2184c61e19ed750a4a168ead9edb230b2e18625486d165dc715
---

# [BuildUsageTagSet](Build.Content.BuildUsageTagSet.md).FilterToSubset

## Declaration

```csharp
public void FilterToSubset(ObjectIdentifier[] objectIds);
```

### Parameters

| Parameter | Description |
| --- | --- |
| objectIds | The set of desired objects. |

### Description

Filters this BuildUsageTagSet instance to remove references to any objects that are not in the array of [ObjectIdentifier](Build.Content.ObjectIdentifier.md)s specified by `objectIds`.

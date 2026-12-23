---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SearchService.AdvancedObjectSelectorParameters-trackingHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SearchService.AdvancedObjectSelectorParameters-trackingHandler.html"
source_sha256: 1e63c8f512a3f0c306fad11e25f86d52a7c9d0b96ee252e9ddda773dfa4b5a88
---

# [AdvancedObjectSelectorParameters](SearchService.AdvancedObjectSelectorParameters.md).trackingHandler

## Declaration

```csharp
public Action<Object> trackingHandler;
```

### Description

Function to call when tracking the selection in the advanced Object Selector. Only available during [AdvancedObjectSelectorEventType.OpenAndSearch](SearchService.AdvancedObjectSelectorEventType.OpenAndSearch.md).

This function takes a single parameter: the object to track, or null to clear the selection.

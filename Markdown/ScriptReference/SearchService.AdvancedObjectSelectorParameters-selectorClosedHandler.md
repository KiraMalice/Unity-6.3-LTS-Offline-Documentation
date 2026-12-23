---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SearchService.AdvancedObjectSelectorParameters-selectorClosedHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SearchService.AdvancedObjectSelectorParameters-selectorClosedHandler.html"
source_sha256: 0f2af86bcaf6e05d27424f501d1562480db5a4885b7c9a4ebefb8e31bad8381a
---

# [AdvancedObjectSelectorParameters](SearchService.AdvancedObjectSelectorParameters.md).selectorClosedHandler

## Declaration

```csharp
public Action<Object,bool> selectorClosedHandler;
```

### Description

Function to call when the advanced Object Selector is closed. Only available during [AdvancedObjectSelectorEventType.OpenAndSearch](SearchService.AdvancedObjectSelectorEventType.OpenAndSearch.md).

This function takes two parameters: the object that was selected, or null if nothing was selected, and a boolean indicating if the selection was canceled or not.

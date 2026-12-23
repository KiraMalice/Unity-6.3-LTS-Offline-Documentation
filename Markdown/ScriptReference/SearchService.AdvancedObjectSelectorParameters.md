---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SearchService.AdvancedObjectSelectorParameters.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SearchService.AdvancedObjectSelectorParameters.html"
source_sha256: d3ea53a3d82510ee152e2f8888c35692f46fae328b268c845097fd38bae84928
---

# AdvancedObjectSelectorParameters

struct in
UnityEditor.SearchService

## Declaration

```csharp

```

### Description

Struct containing the different parameters passed to the advanced object selector.

Not all properties are set for each [AdvancedObjectSelectorEventType](SearchService.AdvancedObjectSelectorEventType.md).

### Properties

| Property | Description |
| --- | --- |
| [context](SearchService.AdvancedObjectSelectorParameters-context.md) | The search context. |
| [searchFilter](SearchService.AdvancedObjectSelectorParameters-searchFilter.md) | Search filter to use. Only available during AdvancedObjectSelectorEventType.SetSearchFilter. |
| [selectorClosedHandler](SearchService.AdvancedObjectSelectorParameters-selectorClosedHandler.md) | Function to call when the advanced Object Selector is closed. Only available during AdvancedObjectSelectorEventType.OpenAndSearch. |
| [trackingHandler](SearchService.AdvancedObjectSelectorParameters-trackingHandler.md) | Function to call when tracking the selection in the advanced Object Selector. Only available during AdvancedObjectSelectorEventType.OpenAndSearch. |

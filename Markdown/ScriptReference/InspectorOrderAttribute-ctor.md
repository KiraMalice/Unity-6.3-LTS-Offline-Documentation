---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/InspectorOrderAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/InspectorOrderAttribute-ctor.html"
source_sha256: f2b8bc00f4d0eea5b5f69b57827ad693d6216d307a13f66c7e7e658e3509f076
---

# InspectorOrderAttribute Constructor

## Declaration

```csharp
public InspectorOrderAttribute(InspectorSort inspectorSort,
InspectorSortDirection sortDirection);
```

### Parameters

| Parameter | Description |
| --- | --- |
| inspectorSort | Defines if enum should be shown sorted by name or by value. |
| sortDirection | Defines if enum should be shown in ascending or descending order. |

### Description

Default constructor initializes the attribute for enum to be shown sorted in UI dropdowns.

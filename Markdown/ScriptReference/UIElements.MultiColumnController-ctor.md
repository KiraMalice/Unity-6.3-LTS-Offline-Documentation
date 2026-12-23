---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.MultiColumnController-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.MultiColumnController-ctor.html"
source_sha256: 97f02065fbf669e0b085494ca1a2bd657b557f2008b34312f4339e51f2d42b4a
---

# MultiColumnController Constructor

## Declaration

```csharp
public MultiColumnController(UIElements.Columns columns,
UIElements.SortColumnDescriptions sortDescriptions,
List<SortColumnDescription> sortedColumns);
```

### Parameters

| Parameter | Description |
| --- | --- |
| columns | The columns data used to initialize the header. |
| sortDescriptions | The sort data used to initialize the header. |
| sortedColumns | The sorted columns for the view. |

### Description

Constructor. It will create the MultiColumnCollectionHeader to use for the view.

The header will be added to the view in the PrepareView phase.

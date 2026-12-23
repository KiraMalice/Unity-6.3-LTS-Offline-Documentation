---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightingExplorerTableColumn.OnGUIDelegate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightingExplorerTableColumn.OnGUIDelegate.html"
source_sha256: f329659781d5caf33e66310823d136e953144e57dc7d6ac57701794f1ee1698d
---

# [LightingExplorerTableColumn](LightingExplorerTableColumn.md).OnGUIDelegate

## Declaration

```csharp
public delegate void OnGUIDelegate(Rect r,
SerializedProperty prop,
SerializedProperty[] dependencies);
```

### Parameters

| Parameter | Description |
| --- | --- |
| r | The current rect for where it will be drawn in the TableView. |
| prop | The property that is specified using ‘propertyName’ in the constructor. |
| dependencies | An array of properties specified by using ‘dependencyIndicies’ in the constructor. |

### Description

A delegate for how to draw the property.

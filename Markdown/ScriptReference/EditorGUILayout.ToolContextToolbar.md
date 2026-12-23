---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.ToolContextToolbar.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.ToolContextToolbar.html"
source_sha256: 392942da2b989a7535bd76bf8f01dbec60f3a68afae59acd3789850b88effa91
---

# [EditorGUILayout](EditorGUILayout.md).ToolContextToolbar

## Declaration

```csharp
public static void ToolContextToolbar(GUIContent content,
IList<T> contexts);
```

### Parameters

| Parameter | Description |
| --- | --- |
| content | An optional prefix label to display before the toolbar. Pass null to omit this prefix. |
| contexts | The collection of editor tools for the toolbar. |

### Description

Makes a toolbar populated with the specified collection of editor tool contexts.

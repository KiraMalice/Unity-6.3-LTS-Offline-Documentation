---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchUtils.ShowColumnEditor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchUtils.ShowColumnEditor.html"
source_sha256: 0b8812c470682c75e1665bc93e59839b902f3b0666893786ef562a9b03f9d089
---

**Method group is Obsolete**

# [SearchUtils](Search.SearchUtils.md).ShowColumnEditor

## Declaration

```csharp
Obsolete 


public static EditorWindow ShowColumnEditor(IMGUI.Controls.MultiColumnHeaderState.Column column,
Action<Column> editHandler);
```

### Parameters

| Parameter | Description |
| --- | --- |
| column | Search column. |
| editHandler | Handler to be notified if the column was edited. |

### Returns

**EditorWindow**
Instance of the editor window. This can be used to manually close the opened window.

### Description

Opens an auxiliary column editor window to allow the user to edit search column properties.

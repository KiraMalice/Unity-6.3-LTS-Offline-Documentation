---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUtility.OpenFilePanelWithFilters.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUtility.OpenFilePanelWithFilters.html"
source_sha256: 318a490b6ed68d730cb048ee85e47e24b79f5de3e46507cbf649fd8e3a7b5cd9
---

# [EditorUtility](EditorUtility.md).OpenFilePanelWithFilters

## Declaration

```csharp
public static string OpenFilePanelWithFilters(string title,
string directory,
string[] filters);
```

### Parameters

| Parameter | Description |
| --- | --- |
| title | The text to display in the title bar of the dialog window. |
| directory | The default file directory that this dialog opens. This parameter is relative to the project directory. For example, "Assets" displays the Assets directory when this dialog opens. |
| filters | File extensions in form: new string[] { "Image files", "png,jpg,jpeg", "All files", "\*" }. |

### Returns

**string**
The fully qualified path name.

### Description

Displays the "open file" dialog and returns the selected path name.

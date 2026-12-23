---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Toolbars.EditorToolbarElementAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Toolbars.EditorToolbarElementAttribute-ctor.html"
source_sha256: a6b0c8d9650b17f5bd617ec63f53d4a153f1dedffa65a4a027b5a9544d4c3e00
---

# EditorToolbarElementAttribute Constructor

## Declaration

```csharp
public EditorToolbarElementAttribute(string id,
params Type[] targetWindows);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | Element's ID. |
| targetWindows | Targeted contexts. |

### Description

The EditorToolbarElement attribute allows you to make available a specific [VisualElement](UIElements.VisualElement.md) for use in an Editor Toolbar.

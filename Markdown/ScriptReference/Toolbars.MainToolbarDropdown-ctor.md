---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Toolbars.MainToolbarDropdown-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Toolbars.MainToolbarDropdown-ctor.html"
source_sha256: 975281fe0596c0e6e33554b8b4fb5075199d7707d93ace4cbf9897fe3a2bb755
---

# MainToolbarDropdown Constructor

## Declaration

```csharp
public MainToolbarDropdown(Toolbars.MainToolbarContent content,
Action<Rect> openDropdown);
```

### Parameters

| Parameter | Description |
| --- | --- |
| content | The visual content for this button. |
| openDropdown | The callback that Unity invokes when the user selects the dropdown. Unity provides the `rect` where the dropdown appears as a parameter. |

### Description

Specify the content and function of a main toolbar dropdown.

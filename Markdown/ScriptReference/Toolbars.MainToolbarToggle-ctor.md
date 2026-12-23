---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Toolbars.MainToolbarToggle-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Toolbars.MainToolbarToggle-ctor.html"
source_sha256: 3db96f0cbd6e3204ace01d8a18086c341af4568901d911a64edc548750751b99
---

# MainToolbarToggle Constructor

## Declaration

```csharp
public MainToolbarToggle(Toolbars.MainToolbarContent content,
bool value,
Action<bool> valueChanged);
```

### Parameters

| Parameter | Description |
| --- | --- |
| content | The visual content of the toggle. |
| value | The state of the toggle:`On` or `Off`. |
| valueChanged | The callback that receives the new state of the toggle when the user selects it. |

### Description

Specify the content and function of a main toolbar toggle.

---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.IRuntimePanel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.IRuntimePanel.html"
source_sha256: 8eb537de24e115687e3bba1f74f844925109b1f3abd36cfa94f9c948643f5d05
---

# IRuntimePanel

interface in
UnityEngine.UIElements

  

Implements interfaces:[IPanel](UIElements.IPanel.md)

## Declaration

```csharp

```

### Description

Interface for classes implementing UI runtime panels.

### Properties

| Property | Description |
| --- | --- |
| [panelSettings](UIElements.IRuntimePanel-panelSettings.md) | The UnityEngine.UIElements.PanelSettings asset associated with this panel. |
| [selectableGameObject](UIElements.IRuntimePanel-selectableGameObject.md) | A GameObject from the Scene that can be used by UnityEngine.EventSystems.EventSystem to get and set focus to this panel. If null, panel focus will be handled independently of Event System selection. |

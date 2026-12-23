---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.IRuntimePanel-selectableGameObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.IRuntimePanel-selectableGameObject.html"
source_sha256: 89094f20b7ae8c3cff85686a2cbdce4568304bfcbd034a1057b08d5337d90e1c
---

# [IRuntimePanel](UIElements.IRuntimePanel.md).selectableGameObject

## Declaration

```csharp
public GameObject selectableGameObject;
```

### Description

A GameObject from the Scene that can be used by UnityEngine.EventSystems.EventSystem
to get and set focus to this panel. If null, panel focus will be handled independently of
Event System selection.

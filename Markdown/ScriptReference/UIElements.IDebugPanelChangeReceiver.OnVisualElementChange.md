---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.IDebugPanelChangeReceiver.OnVisualElementChange.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.IDebugPanelChangeReceiver.OnVisualElementChange.html"
source_sha256: 53e30e3acaa94b9d4478b0beed3a6684059a9ffb1048014760c0ee203472b309
---

# [IDebugPanelChangeReceiver](UIElements.IDebugPanelChangeReceiver.md).OnVisualElementChange

## Declaration

```csharp
public void OnVisualElementChange(UIElements.VisualElement element,
UIElements.VersionChangeType changeType);
```

### Parameters

| Parameter | Description |
| --- | --- |
| element | The element that changed. |
| changeType | A string that contains the comma-separated value of what has changed. |

### Description

Receives notifications for every change that occurs on the panel's visual elements.
This method is exclusively available in development builds and the Editor, as it serves as a debug feature that complements the profiling of an application.

The number of times the callback is called, the value returned, and the order in which they are returned are subject to change between each minor release of Unity, as this is considered internal.
Related to [PanelSettings.SetPanelChangeReceiver](UIElements.PanelSettings.SetPanelChangeReceiver.md)

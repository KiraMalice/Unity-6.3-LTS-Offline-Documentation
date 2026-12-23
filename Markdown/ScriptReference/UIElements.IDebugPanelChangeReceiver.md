---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.IDebugPanelChangeReceiver.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.IDebugPanelChangeReceiver.html"
source_sha256: 1a4e4c831a9c59b069e34b516e65a2129d8208e0cce352a583602cd7591f3e43
---

# IDebugPanelChangeReceiver

interface in
UnityEngine.UIElements

## Declaration

```csharp

```

### Description

Implement this to receive callbacks for visual element changes.
This interface is exclusively available in development builds and the Editor, as it serves as a debug feature that complements the profiling of an application.

Related To [PanelSettings.SetPanelChangeReceiver](UIElements.PanelSettings.SetPanelChangeReceiver.md)

### Public Methods

| Method | Description |
| --- | --- |
| [OnVisualElementChange](UIElements.IDebugPanelChangeReceiver.OnVisualElementChange.md) | Receives notifications for every change that occurs on the panel's visual elements. This method is exclusively available in development builds and the Editor, as it serves as a debug feature that complements the profiling of an application. |

---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UIToolkitInputConfiguration.SetRuntimeInputBackend.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UIToolkitInputConfiguration.SetRuntimeInputBackend.html"
source_sha256: d319318ea9ca3b35d32b324ef409bc10ebd73bcbb685d70678739faa86e515a2
---

**Method group is Obsolete**

# [UIToolkitInputConfiguration](UIElements.UIToolkitInputConfiguration.md).SetRuntimeInputBackend

## Declaration

```csharp
Obsolete 


public static void SetRuntimeInputBackend(UIToolkitInputBackendOption backend);
```

### Parameters

| Parameter | Description |
| --- | --- |
| backend | The input backend to be used as the source of input for UI Toolkit events at runtime. |

### Description

Use this method to activate one of the two input backends available for UIToolkit events at runtime.
The new Input System compatible backend allows the Input System package to send its input to UI Toolkit
directly, removing the need for an UnityEngine.EventSystems.EventSystem in the user scene,
and will automatically fall back to Input Manager input if the Input System package input isn't enabled in
the Player Settings active input handling.
Alternatively, use the legacy backend to always rely on Input Manager input only. In that case,
if the Input Manager is not enabled as an active input handler, UI Toolkit runtime events will not work.

The Input System compatible backend is enabled by default.
Call this method to disable it or to enable it again if it was otherwise disabled.
  
  
Setting the runtime input backend has no impact on Editor-only content such as EditorWindows or
custom inspectors.
  
  
This method has no effect if there is an UnityEngine.EventSystems.EventSystem in the user
scene. In that case, UI Toolkit runtime events will be provided by that EventSystem for as long as it
remains enabled.

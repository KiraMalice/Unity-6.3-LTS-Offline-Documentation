---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IDataModeController.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IDataModeController.html"
source_sha256: f0462812b1831b8bb00fecdcc54749fc548bb552c2c430c517f25eb268d05cdf
---

# IDataModeController

interface in
UnityEditor

## Declaration

```csharp

```

### Description

Interface with which any [EditorWindow](EditorWindow.md) can interact with [DataMode](DataMode.md) functionalities. To obtain an instance, use [EditorWindow.dataModeController](EditorWindow-dataModeController.md).

This interface displays a switch in the docking area when the window is visible and has more than one supported DataModes.

### Properties

| Property | Description |
| --- | --- |
| [dataMode](IDataModeController-dataMode.md) | Returns the DataMode currently active for the EditorWindow that owns this instance of IDataModeController. |

### Public Methods

| Method | Description |
| --- | --- |
| [TryChangeDataMode](IDataModeController.TryChangeDataMode.md) | Requests a DataMode change for the EditorWindow. |
| [UpdateSupportedDataModes](IDataModeController.UpdateSupportedDataModes.md) | Updates the list of DataModes that the EditorWindow supports, and sets the preferred DataMode to use when the DataMode switcher UI is set to Automatic. |

### Events

| Event | Description |
| --- | --- |
| [dataModeChanged](IDataModeController-dataModeChanged.md) | Event for subscribing to DataMode changes. |

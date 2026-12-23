---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IDataModeController.UpdateSupportedDataModes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IDataModeController.UpdateSupportedDataModes.html"
source_sha256: 73d6f665d1a67506203a3d68e6e5d6998796bd5eb615ce09d32edbfd1ae21200
---

# [IDataModeController](IDataModeController.md).UpdateSupportedDataModes

## Declaration

```csharp
public void UpdateSupportedDataModes(IList<DataMode> supportedDataMode,
DataMode preferredDataMode);
```

### Parameters

| Parameter | Description |
| --- | --- |
| supportedDataMode | A list of the supported DataModes. |
| preferredDataMode | Preferred data mode to use given the current context when the DataMode switcher UI is set to Automatic. |

### Description

Updates the list of [DataMode](DataMode.md)s that the [EditorWindow](EditorWindow.md) supports, and sets the preferred DataMode to use when the DataMode switcher UI is set to Automatic.

If the DataMode switcher UI is currently set to Automatic, the Editor window also changes to that preferred DataMode.

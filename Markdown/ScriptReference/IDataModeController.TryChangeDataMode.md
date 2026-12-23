---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IDataModeController.TryChangeDataMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IDataModeController.TryChangeDataMode.html"
source_sha256: efed2d7b94204889d63788ccffbda57654bc3ca0d82b2c37233b4bf15871c2d6
---

# [IDataModeController](IDataModeController.md).TryChangeDataMode

## Declaration

```csharp
public bool TryChangeDataMode(DataMode newDataMode);
```

### Parameters

| Parameter | Description |
| --- | --- |
| newDataMode | The DataMode to which the Editor window should change. |

### Returns

**bool**
Whether current Editor window has changed to the requested DataMode.

### Description

Requests a [DataMode](DataMode.md) change for the [EditorWindow](EditorWindow.md).

If the DataMode isn't supported or if the DataMode switcher UI isn't set to Automatic, the change request won't work.

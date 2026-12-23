---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.MultiColumnHeaderState.CanOverwriteSerializedFields.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.MultiColumnHeaderState.CanOverwriteSerializedFields.html"
source_sha256: 47c4c2bcb740c7709d909d63178d2228ccc87a402f80f64347127ee7e144138d
---

# [MultiColumnHeaderState](IMGUI.Controls.MultiColumnHeaderState.md).CanOverwriteSerializedFields

## Declaration

```csharp
public static bool CanOverwriteSerializedFields(IMGUI.Controls.MultiColumnHeaderState source,
IMGUI.Controls.MultiColumnHeaderState destination);
```

### Parameters

| Parameter | Description |
| --- | --- |
| source | State that have serialized data to be transfered to the destination state. |
| destination | Destination state. |

### Returns

**bool**
Returns true if the source state have the same number of columns as the destination state.

### Description

Checks if the source state can transfer its serialized data to the destination state.

Some of the fields in the MultiColumnHeader state are serializable so they can be preserved between assembly reloads and/or when restarting Unity. The non-serialized fields have to be reconstructed. After having reconstructed the state use this method before calling [OverwriteSerializedFields](IMGUI.Controls.MultiColumnHeaderState.OverwriteSerializedFields.md) to apply any serialized fields from a previous session.  
  
Additional resources: [OverwriteSerializedFields](IMGUI.Controls.MultiColumnHeaderState.OverwriteSerializedFields.md).

---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.MultiColumnHeaderState.OverwriteSerializedFields.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.MultiColumnHeaderState.OverwriteSerializedFields.html"
source_sha256: d9010f6c64ac0ef7f1fa773e50a59912006460f4f8543a4f4046676b7ae485d8
---

# [MultiColumnHeaderState](IMGUI.Controls.MultiColumnHeaderState.md).OverwriteSerializedFields

## Declaration

```csharp
public static void OverwriteSerializedFields(IMGUI.Controls.MultiColumnHeaderState source,
IMGUI.Controls.MultiColumnHeaderState destination);
```

### Parameters

| Parameter | Description |
| --- | --- |
| source | State that have serialized data to be transfered to the destination state. |
| destination | Destination state. |

### Description

Overwrites the seralized fields from the source state to the destination state.

Some of the fields in the MultiColumnHeader state are serializable so they can be preserved between assembly reloads and/or when restarting Unity. The non-serialized fields have to be reconstructed. After having reconstructed the state use this method to apply any serialized fields from a previous session. Ensure to check if the data can be overwritten using [CanOverwriteSerializedFields](IMGUI.Controls.MultiColumnHeaderState.CanOverwriteSerializedFields.md)  
  
Additional resources: [CanOverwriteSerializedFields](IMGUI.Controls.MultiColumnHeaderState.CanOverwriteSerializedFields.md).

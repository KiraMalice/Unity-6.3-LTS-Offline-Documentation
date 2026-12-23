---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialEditor.RegisterPropertyChangeUndo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialEditor.RegisterPropertyChangeUndo.html"
source_sha256: 5b0d1d9fb187466aefdc648f7dd295e1062dbc327f2291f016b79882973f15dc
---

# [MaterialEditor](MaterialEditor.md).RegisterPropertyChangeUndo

## Declaration

```csharp
public void RegisterPropertyChangeUndo(string label);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | Undo Label. |

### Description

Call this when you change a material property. It will add an undo for the action.

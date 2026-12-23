---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Undo.PostprocessModifications.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Undo.PostprocessModifications.html"
source_sha256: 558f60a51d15010973eb54d119966e5ae3595ba19a32e2a65e40af7f0c123b47
---

# [Undo](Undo.md).PostprocessModifications

## Declaration

```csharp
public delegate UndoPropertyModification[] PostprocessModifications(UndoPropertyModification[] modifications);
```

### Parameters

| Parameter | Description |
| --- | --- |
| modifications | The set of property modifications to process. |

### Description

Delegate used for [postprocessModifications](Undo-postprocessModifications.md).

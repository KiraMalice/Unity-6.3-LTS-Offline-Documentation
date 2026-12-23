---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Undo-isProcessing.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Undo-isProcessing.html"
source_sha256: 3ed3262101b64cb1a8a120ff128ecfa57ddb29f4131078096bd9a3bcdc69de65
---

# [Undo](Undo.md).isProcessing

## Declaration

```csharp
public static bool isProcessing;
```

### Description

Returns `true` if the editor is currently processing undo or redo operations, `false` otherwise.

**Note:** it is forbidden to call [RegisterCreatedObjectUndo](Undo.RegisterCreatedObjectUndo.md) while this value is `true`.

---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Undo.FlushUndoRecordObjects.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Undo.FlushUndoRecordObjects.html"
source_sha256: da37e727afc30ef732117ec61e572283863e0d775bced041e62dd638df394958
---

# [Undo](Undo.md).FlushUndoRecordObjects

## Declaration

```csharp
public static void FlushUndoRecordObjects();
```

### Description

Ensure objects recorded using [RecordObject](Undo.RecordObject.md) or [RecordObjects](Undo.RecordObjects.md) are registered as an undoable action. In most cases there is no reason to invoke [FlushUndoRecordObjects](Undo.FlushUndoRecordObjects.md) since it's automatically done right after mouse-up and certain other events that conventionally marks the end of an action.

---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Undo.RecordObjects.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Undo.RecordObjects.html"
source_sha256: b87aa3ff81868f2098bc42f6b25951ab6a024325a8d7da6d9d60a9a20aba54cf
---

# [Undo](Undo.md).RecordObjects

## Declaration

```csharp
public static void RecordObjects(Object[] objectsToUndo,
string name);
```

### Description

Records multiple undoable objects in a single call. This is the same as calling Undo.RecordObject multiple times.

**Important:** To correctly handle instances where *objectToUndo* is an instance of a Prefab, [PrefabUtility.RecordPrefabInstancePropertyModifications](PrefabUtility.RecordPrefabInstancePropertyModifications.md) must be called after RecordObject.  
  
 Additional resources: [Undo.RecordObject](Undo.RecordObject.md).

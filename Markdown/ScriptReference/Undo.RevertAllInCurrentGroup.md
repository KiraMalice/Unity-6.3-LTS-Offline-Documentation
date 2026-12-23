---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Undo.RevertAllInCurrentGroup.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Undo.RevertAllInCurrentGroup.html"
source_sha256: e0632d37e575937df9ce738dbc70e16d026234ea0b37046c7854dc2eba36aa20
---

# [Undo](Undo.md).RevertAllInCurrentGroup

## Declaration

```csharp
public static void RevertAllInCurrentGroup();
```

### Description

Performs the last undo operation but does not record a redo operation.

This is useful when you want to simply revert the last performed action. In Unity the escape is commonly used to execute this function.

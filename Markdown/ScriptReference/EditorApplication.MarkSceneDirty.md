---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorApplication.MarkSceneDirty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorApplication.MarkSceneDirty.html"
source_sha256: e915a76d4ef2bafba08a466a81fec62dfbb6874f6bc3fcd8e183ec8074d1985f
---

**Method group is Obsolete**

# [EditorApplication](EditorApplication.md).MarkSceneDirty

## Declaration

```csharp
Obsolete 


public static void MarkSceneDirty();
```

### Description

Explicitly mark the current opened Scene as modified.

Normally, an operation resulting in a Scene file change should register itself with the undo system, which automatically handles Scene dirty state tracking. However, if for whatever reason you can't make the operation undoable, you can use this function to explicitly mark the Scene as modified, so that the user will be prompted to save the Scene when it's being closed.

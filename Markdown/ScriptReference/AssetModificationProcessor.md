---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetModificationProcessor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetModificationProcessor.html"
source_sha256: 62242847eb684c6d34e7b9dad4e294e7462f0da34dcf7def2d58e2e8e788a94b
---

# AssetModificationProcessor

class in
UnityEditor

## Declaration

```csharp

```

### Description

AssetModificationProcessor lets you hook into saving of serialized assets and
scenes which are edited inside Unity.

This lets you prevent writing of assets by Unity for integration with VCS
solutions like Perforce which require locking of files.  
  
 This can be used as a callback to know when Assets are saved. You can then make
actions such as run code generator.

### Messages

| Message | Description |
| --- | --- |
| [CanOpenForEdit](AssetModificationProcessor.CanOpenForEdit.md) | This is called by Unity when inspecting assets to determine if they can potentially be opened for editing. |
| [FileModeChanged](AssetModificationProcessor.FileModeChanged.md) | Unity calls this method when file mode has been changed for one or more files. |
| [IsOpenForEdit](AssetModificationProcessor.IsOpenForEdit.md) | This is called by Unity when inspecting assets to determine if an editor should be disabled. |
| [MakeEditable](AssetModificationProcessor.MakeEditable.md) | Unity calls this method when one or more files need to be opened for editing. |
| [OnWillCreateAsset](AssetModificationProcessor.OnWillCreateAsset.md) | Unity calls this method when it is about to create an Asset you haven't imported (for example, .meta files). |
| [OnWillDeleteAsset](AssetModificationProcessor.OnWillDeleteAsset.md) | This is called by Unity when it is about to delete an asset from disk. |
| [OnWillMoveAsset](AssetModificationProcessor.OnWillMoveAsset.md) | Unity calls this method when it is about to move an Asset on disk. |
| [OnWillSaveAssets](AssetModificationProcessor.OnWillSaveAssets.md) | This is called by Unity when it is about to write serialized assets or Scene files to disk. |

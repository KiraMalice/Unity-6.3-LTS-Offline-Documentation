---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.RefreshImportMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.RefreshImportMode.html"
source_sha256: b651c76bce6c8220d742fb715f6ca448a54db150a72c46a7fa07ae4f39674889
---

# RefreshImportMode

enumeration

## Declaration

```csharp

```

### Description

Options that control whether the Editor imports assets in the Editor process, or in parallel in import worker processes, during an Asset Database refresh.

To read the mode that the Asset Database currently uses, use [AssetDatabase.ActiveRefreshImportMode](AssetDatabase.ActiveRefreshImportMode.md). For more information, refer to [Editor settings](../Manual/class-EditorManager.md) and [Import assets simultaneously](../Manual/ParallelImport.md).

### Properties

| Property | Description |
| --- | --- |
| [InProcess](AssetDatabase.RefreshImportMode.InProcess.md) | Unity imports all assets sequentially in the Editor process. |
| [OutOfProcessPerQueue](AssetDatabase.RefreshImportMode.OutOfProcessPerQueue.md) | Unity imports assets in parallel in import worker processes, based on which importer handles them, and imports the rest of the assets in the Editor process. |

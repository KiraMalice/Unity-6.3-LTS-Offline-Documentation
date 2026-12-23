---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.ActiveRefreshImportMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.ActiveRefreshImportMode.html"
source_sha256: 5e9f4b8f2fe35ce4c65d183dc3be6e1fdb79311280046428f47317b6fb9a5656
---

# [AssetDatabase](AssetDatabase.md).ActiveRefreshImportMode

## Declaration

```csharp
public static AssetDatabase.RefreshImportMode ActiveRefreshImportMode;
```

### Description

The refresh import mode that the Asset Database uses to import assets.

This mode determines whether the Editor imports assets in the Editor process, or in parallel in import worker processes, during an Asset Database refresh. For the available modes, refer to [RefreshImportMode](AssetDatabase.RefreshImportMode.md).  
  
The initial value comes from the  [\_\_Parallel Import\_\_ setting](../Manual/class-EditorManager.md), which you can also read and write with [EditorSettings.refreshImportMode](EditorSettings-refreshImportMode.md). The `-refreshImportMode` command line argument overrides that setting.  
  
Unity applies this property to the current session only and doesn't save the value. To change the mode for the project, set [EditorSettings.refreshImportMode](EditorSettings-refreshImportMode.md) instead.

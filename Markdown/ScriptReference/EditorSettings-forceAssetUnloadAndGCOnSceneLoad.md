---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorSettings-forceAssetUnloadAndGCOnSceneLoad.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorSettings-forceAssetUnloadAndGCOnSceneLoad.html"
source_sha256: 4d4361d78150dcea95e6ae4b3db4fee0a02651bc5b44b2d6f9143b5cd6ba564b
---

# [EditorSettings](EditorSettings.md).forceAssetUnloadAndGCOnSceneLoad

## Declaration

```csharp
public static bool forceAssetUnloadAndGCOnSceneLoad;
```

### Description

Forces a managed heap garbage collection and unloads unused assets after loading a scene in single mode in the Editor or exiting Prefab Mode. Disabling this can improve performance if you do not rely on managed class finalizers being called at that time.

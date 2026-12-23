---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.UnloadPrefabContents.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.UnloadPrefabContents.html"
source_sha256: 568fa6dda479abb3d61da903522a01759523a516348a07fd2f04cb7902e4d529
---

# [PrefabUtility](PrefabUtility.md).UnloadPrefabContents

## Declaration

```csharp
public static void UnloadPrefabContents(GameObject contentsRoot);
```

### Parameters

| Parameter | Description |
| --- | --- |
| contentsRoot | The root of the loaded Prefab contents. |

### Description

Releases the content from a Prefab previously loaded with LoadPrefabContents from memory.

This will destroy the GameObject in memory and release the isolated Scene used to contain the Prefab content.  
  
The root GameObject will not be available after this call. The Prefab Asset itself is not affected by this call.  
  
Additional resources: [PrefabUtility.LoadPrefabContents](PrefabUtility.LoadPrefabContents.md), [PrefabUtility.SaveAsPrefabAsset](PrefabUtility.SaveAsPrefabAsset.md), [EditPrefabContentsScope](PrefabUtility.EditPrefabContentsScope.md).

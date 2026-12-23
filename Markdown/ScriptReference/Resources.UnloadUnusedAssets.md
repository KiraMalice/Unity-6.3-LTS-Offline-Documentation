---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Resources.UnloadUnusedAssets.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Resources.UnloadUnusedAssets.html"
source_sha256: 3bc863a04312ea0cd6b640ddb74842415dccfcba9b026ee3a7a49ae13c2f20cb
---

# [Resources](Resources.md).UnloadUnusedAssets

## Declaration

```csharp
public static AsyncOperation UnloadUnusedAssets();
```

### Returns

**AsyncOperation**
Object on which you can yield to wait until the operation completes.

### Description

Unloads assets that are not used.

An asset is deemed to be unused if it isn't reached after walking the whole game object hierarchy, including script components. Static variables are also examined.  
  
The script execution stack, however, is **not** examined so an asset referenced only from within the script stack will be unloaded. All assets other than ScriptableObjects are loaded back in the next time one of its properties or methods is used. This requires extra care for assets which have been modified in memory. Make sure to call [EditorUtility.SetDirty](EditorUtility.SetDirty.md) before an asset garbage collection is triggered.  
  
Additional resources: [EditorUtility.UnloadUnusedAssetsImmediate](EditorUtility.UnloadUnusedAssetsImmediate.md).

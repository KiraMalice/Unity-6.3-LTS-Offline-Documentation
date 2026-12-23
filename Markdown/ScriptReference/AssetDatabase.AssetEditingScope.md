---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.AssetEditingScope.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.AssetEditingScope.html"
source_sha256: 3d3f6f7ce166055b43627721cc877bdd71f2c66013e8a7d70d0e7717a77bba59
---

# AssetEditingScope

class in
UnityEditor

## Declaration

```csharp

```

### Description

Places the Asset Database into a state that temporarily prevents automatic import, allowing you to group several asset imports together into one larger import.

This class allows you to pause the Asset Database's automatic import of new or modified assets. This is useful if you want to perform actions via script that make multiple changes to assets without the Asset Database importing each change in a separate import process.   
  
Instead, you can pause imports, make multiple changes, then resume imports, which means Unity will only perform one input process for all the changes you made while the importing was paused.  
  
This class is an alternative to the [AssetDatabase.StartAssetEditing](AssetDatabase.StartAssetEditing.md) and [AssetDatabase.StopAssetEditing](AssetDatabase.StopAssetEditing.md) methods, which serve the same purpose.  
  
The `AssetEditingScope` class is intended to be used within a `using` statement, which automatically disposes of the class, as in the following example:

```csharp
using UnityEngine;
using UnityEditor;

public class AssetEditingScopeExample : MonoBehaviour
{
    [MenuItem("APIExamples/AssetEditingScope")]
    static void CallAssetDatabaseAPIsBetweenAssetEditingScope()
    {
        // Place the Asset Database in a state where
        // importing is suspended for most APIs
        using (var editingScope = new AssetDatabase.AssetEditingScope())
        {
            // Modify the assets however we like
            AssetDatabase.CopyAsset("Assets/CopyAsset.txt", "Assets/Text/CopyAsset.txt");
            AssetDatabase.MoveAsset("Assets/MoveAsset.txt", "Assets/Text/MoveAsset.txt");
        }
        // Assets will now be imported again, as editingScope has been disposed.
    }
}
```

If you use it in a different context other than a `using` statement, you must ensure that its `Dispose()` method is called or the Asset Database will remain in a paused state.  
  
Additional resources: [AssetDatabase.StartAssetEditing](AssetDatabase.StartAssetEditing.md), [AssetDatabase.StopAssetEditing](AssetDatabase.StopAssetEditing.md).

### Constructors

| Constructor | Description |
| --- | --- |
| [AssetDatabase.AssetEditingScope](AssetDatabase.AssetEditingScope-ctor.md) | Instantiates AssetEditingScope. Equivalent to calling AssetDatabase.StartAssetEditing(). |

### Public Methods

| Method | Description |
| --- | --- |
| [Dispose](AssetDatabase.AssetEditingScope.Dispose.md) | Disposes of AssetEditingScope. Equivalent to calling AssetDatabase.StopAssetEditing(). |

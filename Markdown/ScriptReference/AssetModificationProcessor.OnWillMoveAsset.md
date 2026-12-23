---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetModificationProcessor.OnWillMoveAsset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetModificationProcessor.OnWillMoveAsset.html"
source_sha256: f65eb840648a06d19bfeac442316b689d932957347da7a9b79d65b447e1b2449
---

# [AssetModificationProcessor](AssetModificationProcessor.md).OnWillMoveAsset(string,string)

## Declaration

```csharp

```

### Description

Unity calls this method when it is about to move an Asset on disk.

Implement this method to customize the actions Unity performs when moving an Asset inside the Editor. This method allows you to move the Asset yourself but, if you do, please remember to return the correct enum. Alternatively, you can perform some processing and let Unity move the file.
The moving of the asset can be prevented by returning [AssetMoveResult.FailedMove](AssetMoveResult.FailedMove.md)
You should not call any Unity AssetDatabase API from within this callback, preferably restrict yourself to the usage of file operations or VCS APIs.

```csharp
using UnityEditor;
using UnityEngine;

public class CustomAssetModificationProcessor : UnityEditor.AssetModificationProcessor
{
    private static AssetMoveResult OnWillMoveAsset(string sourcePath, string destinationPath)
    {
        Debug.Log("Source path: " + sourcePath + ". Destination path: " + destinationPath + ".");
        AssetMoveResult assetMoveResult = AssetMoveResult.DidMove;

        // Perform operations on the asset and set the value of 'assetMoveResult' accordingly.

        return assetMoveResult;
    }
}
```

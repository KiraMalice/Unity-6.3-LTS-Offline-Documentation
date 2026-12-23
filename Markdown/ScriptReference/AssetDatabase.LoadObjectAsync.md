---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.LoadObjectAsync.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.LoadObjectAsync.html"
source_sha256: 9d5a4d8b801edd4fa2a61459d9d27a478ea280d8741d8c08143b2d5031b1df0a
---

# [AssetDatabase](AssetDatabase.md).LoadObjectAsync

## Declaration

```csharp
public static AssetDatabaseLoadOperation LoadObjectAsync(string assetPath,
long localId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assetPath | Path of the asset to load. |
| localId | The local identifier of the object that you want to load. This allows you to load a specific object and its dependencies as opposed to the entire asset. |

### Returns

**AssetDatabaseLoadOperation**
A UnityEditor.AssetDatabaseLoadOperation which you can use to track the progress of the operation.

### Description

Loads a specific Object and its dependencies from an Asset file asynchronously.

All paths are relative to the project folder, for example: "Assets/MyTextures/hello.png".  
  
Additional resources: [AssetDatabase.TryGetGUIDAndLocalFileIdentifier](AssetDatabase.TryGetGUIDAndLocalFileIdentifier.md), [GlobalObjectId.targetObjectId](GlobalObjectId-targetObjectId.md).

```csharp
using UnityEngine;
using UnityEditor;
using System.Collections;

public class MyPlayer : MonoBehaviour
{
    public IEnumerator Start()
    {
        // This will load all objects in the fbx and return a single Mesh object.
        Mesh m = AssetDatabase.LoadAssetAtPath<Mesh>("Assets/test.fbx");

        AssetDatabase.TryGetGUIDAndLocalFileIdentifier(m, out string guid, out long localId);

        // At some point after the Mesh may or may not have unloaded we can reload just the mesh
        AssetDatabaseLoadOperation op = AssetDatabase.LoadObjectAsync("Assets/test.fbx", localId);

        // yield until the operation is completed
        while (!op.isDone)
            yield return null;

        Mesh reloadedMesh = (Mesh)op.LoadedObject;
    }
}
```

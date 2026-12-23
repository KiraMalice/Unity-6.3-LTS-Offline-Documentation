---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.IProcessScene.OnProcessScene.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.IProcessScene.OnProcessScene.html"
source_sha256: fa1ceeed5eb9bb5fbcb2522720626979f59fecbbb2158d6831cd8f8398baf95d
---

**Method group is Obsolete**

# [IProcessScene](Build.IProcessScene.md).OnProcessScene

## Declaration

```csharp
Obsolete 


public void OnProcessScene(SceneManagement.Scene scene);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scene | The scene Unity is currently processing during the build. |

### Description

Implement this method to receive a callback for each scene during the build.

```csharp
using UnityEditor;
using UnityEditor.Build;
using UnityEngine;

class MyCustomBuildProcessor : IProcessScene
{
    public int callbackOrder { get { return 0; } }
    public void OnProcessScene(UnityEngine.SceneManagement.Scene scene)
    {
        Debug.Log("MyCustomBuildProcessor.OnProcessScene " + scene.name);
    }
}
```

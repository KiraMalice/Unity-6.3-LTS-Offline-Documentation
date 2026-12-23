---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ObjectFactory.CreateGameObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ObjectFactory.CreateGameObject.html"
source_sha256: 2ab12712355ceb199b373af23e49f9d1814a645e22f03aa9afe0c490380e4b09
---

# [ObjectFactory](ObjectFactory.md).CreateGameObject

## Declaration

```csharp
public static GameObject CreateGameObject(string name,
params Type[] types);
```

## Declaration

```csharp
public static GameObject CreateGameObject(SceneManagement.Scene scene,
HideFlags hideFlags,
string name,
params Type[] types);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Name of the GameObject. |
| types | The optional types to add to the GameObject when created. |
| scene | Scene where the GameObject should be created. |
| hideFlags | HideFlags to assign to the GameObject. |

### Returns

**GameObject**
Returns the GameObject that was created.

### Description

Creates a new GameObject.

```csharp
using UnityEngine;
using UnityEditor;

public class CreateComponentExample
{
    [MenuItem("ObjectFactoryExample/Create Camera GameObject")]
    public void CreateCameraEditor()
    {
        Selection.activeGameObject = ObjectFactory.CreateGameObject("Camera", typeof(Camera));
    }
}
```

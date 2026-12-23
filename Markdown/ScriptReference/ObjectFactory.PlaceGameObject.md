---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ObjectFactory.PlaceGameObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ObjectFactory.PlaceGameObject.html"
source_sha256: 2a08ad9b47a314d9d64fcec986a78a6347841f025ff4ff39f56d7999f8f7fda2
---

# [ObjectFactory](ObjectFactory.md).PlaceGameObject

## Declaration

```csharp
public static void PlaceGameObject(GameObject go,
GameObject parent);
```

### Parameters

| Parameter | Description |
| --- | --- |
| go | The GameObject to be initialized. |
| parent | An optional GameObject to be set as the parent. |

### Description

Place the given GameObject in the Scene View using the same preferences as built-in Unity GameObjects.

Use this method to create GameObjects centered in the Scene View or at world origin, depending on user preference. This method also ensures that the GameObject has a unique name, also as defined by preferences.

```csharp
using UnityEditor;
using UnityEngine;

// Creates a new GameObject with the same preferences that built-in GameObjects instantiate with.
class CreateGameObjectExample
{
    [MenuItem("GameObject/3D Object/My Cube")]
    static void CreateCube(MenuCommand command)
    {
        var gameObject = ObjectFactory.CreatePrimitive(PrimitiveType.Cube);
        ObjectFactory.PlaceGameObject(gameObject, command.context as GameObject);
    }
}
```

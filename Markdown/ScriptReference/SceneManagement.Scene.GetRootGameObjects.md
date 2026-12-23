---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.Scene.GetRootGameObjects.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.Scene.GetRootGameObjects.html"
source_sha256: 2d60dd9b3a7a5b3a74adfd69a0ec0053282661da9688ce0d3a1d8e2ea070118c
---

# [Scene](SceneManagement.Scene.md).GetRootGameObjects

## Declaration

```csharp
public GameObject[] GetRootGameObjects();
```

### Returns

**GameObject[]**
An array of game objects.

### Description

Returns all the root game objects in the Scene.

---

## Declaration

```csharp
public void GetRootGameObjects(List<GameObject> rootGameObjects);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rootGameObjects | A list which is used to return the root game objects. |

### Description

Returns all the root game objects in the Scene.

Please make sure the list capacity is bigger than Scene.rootCount, then Unity will not allocate memory internally.

---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.UnloadSceneOptions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.UnloadSceneOptions.html"
source_sha256: 25c0883b9d0bd813841b40cc9719b2c88ad28a4951f54a4e4647bb7927dee3c8
---

# UnloadSceneOptions

enumeration

## Declaration

```csharp

```

### Description

Scene unloading options passed to SceneManager.UnloadScene.

### Properties

| Property | Description |
| --- | --- |
| [None](SceneManagement.UnloadSceneOptions.None.md) | Unload the scene without any special options. |
| [UnloadAllEmbeddedSceneObjects](SceneManagement.UnloadSceneOptions.UnloadAllEmbeddedSceneObjects.md) | Unloads all objects that are loaded from the scene's serialized file. Without this flag, only GameObject and Components within the scene's hierarchy are unloaded.Note: Objects that are dynamically created during the build process can be embedded in the scene's serialized file. This can occur when asset types are created and referenced inside the scene's post-processor callback. Some examples of these types are textures, meshes, and scriptable objects. Assets from your assets folder are not embedded in the scene's serialized file. Note: This flag does not unload assets which can be referenced by other scenes. |

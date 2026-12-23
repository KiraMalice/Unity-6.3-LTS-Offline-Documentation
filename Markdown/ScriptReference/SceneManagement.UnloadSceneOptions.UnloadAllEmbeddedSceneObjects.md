---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.UnloadSceneOptions.UnloadAllEmbeddedSceneObjects.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.UnloadSceneOptions.UnloadAllEmbeddedSceneObjects.html"
source_sha256: 514e188bcdc11807b3154cdedcafe80a9c0228a89ad6144f827fcc9d4539204b
---

# [UnloadSceneOptions](SceneManagement.UnloadSceneOptions.md).UnloadAllEmbeddedSceneObjects

## Declaration

```csharp

```

### Description

Unloads all objects that are loaded from the scene's serialized file. Without this flag, only GameObject and Components within the scene's hierarchy are unloaded.  
  
**Note:** Objects that are dynamically created during the build process can be embedded in the scene's serialized file. This can occur when asset types are created and referenced inside the scene's post-processor callback. Some examples of these types are textures, meshes, and scriptable objects. Assets from your assets folder are not embedded in the scene's serialized file.
**Note:** This flag does not unload assets which can be referenced by other scenes.

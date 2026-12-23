---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UnityEngine.ContentLoadModule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UnityEngine.ContentLoadModule.html"
source_sha256: a1a41a451c2569b819871e9d72f1a3effee9a1d84df0a3865f2e518864c26b39
---

# UnityEngine.ContentLoadModule

## Declaration

```csharp

```

### Description

The ContentLoad module implements the ContentLoadInterface class and related APIs to load data from ContentFiles.

### Classes

| Class | Description |
| --- | --- |
| [ContentLoadInterface](Unity.Loading.ContentLoadInterface.md) | API Interface for loading and unloading Content files. |

### Structs

| Struct | Description |
| --- | --- |
| [ContentFile](Unity.Loading.ContentFile.md) | This struct acts like a handle for accessing a file loaded by ContentLoadInterface.LoadContentFileAsync. You can use it to access the status and results of the load operation. |
| [ContentFileUnloadHandle](Unity.Loading.ContentFileUnloadHandle.md) | A handle that can be used to track the progress of an unload operation. This is returned from ContentFile.UnloadAsync. |
| [ContentSceneFile](Unity.Loading.ContentSceneFile.md) | The handle returned from ContentLoadInterface.LoadSceneAsync. You can use this handle to access the status and results of the load operation. |
| [ContentSceneParameters](Unity.Loading.ContentSceneParameters.md) | This struct collects all the ContentLoadInterface.LoadSceneAsync parameters in to a single place. |

### Enumerations

| Enumeration | Description |
| --- | --- |
| [LoadingStatus](Unity.Loading.LoadingStatus.md) | The loading status of a ContentFile. |
| [SceneLoadingStatus](Unity.Loading.SceneLoadingStatus.md) | The loading status of a ContentSceneFile. This is accessed by ContentSceneFile.Status. |

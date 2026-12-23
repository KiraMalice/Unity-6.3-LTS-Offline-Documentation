---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Loading.ContentFile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Loading.ContentFile.html"
source_sha256: 1e635e7e32c77a6c2ee059872791862b699f71a9e71d45d8f3b3187a4e59a0b2
---

# ContentFile

struct in
Unity.Loading

/

Implemented in:[UnityEngine.ContentLoadModule](UnityEngine.ContentLoadModule.md)

## Declaration

```csharp

```

### Description

This struct acts like a handle for accessing a file loaded by [ContentLoadInterface.LoadContentFileAsync](Unity.Loading.ContentLoadInterface.LoadContentFileAsync.md). You can use it to access the status and results of the load operation.

### Static Properties

| Property | Description |
| --- | --- |
| [GlobalTableDependency](Unity.Loading.ContentFile.GlobalTableDependency.md) | This ContentFile can be passed as a dependency to ContentLoadInterface.LoadContentFileAsync or ContentLoadInterface.LoadSceneAsync to indicate that the external file dependencies should be resolved through the global PersistentManager table. For example, this could be used when the ContentFile references a file loaded through the PersistentManager such as "unity default resources". |

### Properties

| Property | Description |
| --- | --- |
| [IsValid](Unity.Loading.ContentFile.IsValid.md) | Returns true if the ContentFile handle is valid. |
| [LoadingStatus](Unity.Loading.ContentFile.LoadingStatus.md) | The loading status of the ContentFile. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetObject](Unity.Loading.ContentFile.GetObject.md) | Used to access objects within the ContentFile by local file identifier. |
| [GetObjects](Unity.Loading.ContentFile.GetObjects.md) | This function can be used to access all the Objects loaded in the ContentFile. |
| [UnloadAsync](Unity.Loading.ContentFile.UnloadAsync.md) | Begin an asynchronous unload of the ContentFile. |
| [WaitForCompletion](Unity.Loading.ContentFile.WaitForCompletion.md) | Blocks on the main thread until the load operation completes. This function can be slow and so should be used carefully to avoid frame rate stuttering. |

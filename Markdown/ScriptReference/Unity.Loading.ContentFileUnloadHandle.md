---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Loading.ContentFileUnloadHandle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Loading.ContentFileUnloadHandle.html"
source_sha256: f5f97a5221989a9e9cba20c2b2cf902b110a14eba01a1c7a8076906b34667fec
---

# ContentFileUnloadHandle

struct in
Unity.Loading

/

Implemented in:[UnityEngine.ContentLoadModule](UnityEngine.ContentLoadModule.md)

## Declaration

```csharp

```

### Description

A handle that can be used to track the progress of an unload operation. This is returned from [ContentFile.UnloadAsync](Unity.Loading.ContentFile.UnloadAsync.md).

### Properties

| Property | Description |
| --- | --- |
| [IsCompleted](Unity.Loading.ContentFileUnloadHandle.IsCompleted.md) | Returns true if the unload operation has completed. |

### Public Methods

| Method | Description |
| --- | --- |
| [WaitForCompletion](Unity.Loading.ContentFileUnloadHandle.WaitForCompletion.md) | Blocks on the main thread until the unload operation completes. This function can be slow and so should be used carefully to avoid frame rate stuttering. |

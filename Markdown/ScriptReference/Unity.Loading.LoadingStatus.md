---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Loading.LoadingStatus.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Loading.LoadingStatus.html"
source_sha256: 9485882bffab76125cc71b4bccc39752e4219bed33917ef848bac7f38f23b3bb
---

# LoadingStatus

enumeration

## Declaration

```csharp

```

### Description

The loading status of a [ContentFile](Unity.Loading.ContentFile.md).

### Properties

| Property | Description |
| --- | --- |
| [InProgress](Unity.Loading.LoadingStatus.InProgress.md) | The ContentFile is actively loading. |
| [Completed](Unity.Loading.LoadingStatus.Completed.md) | The ContentFile has loaded successfully. |
| [Failed](Unity.Loading.LoadingStatus.Failed.md) | The ContentFile failed to load. Be sure to still call ContentFile.UnloadAsync to free internal resources. |

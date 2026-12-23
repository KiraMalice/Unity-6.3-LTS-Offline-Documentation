---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Loading.ContentLoadInterface.GetContentFiles.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Loading.ContentLoadInterface.GetContentFiles.html"
source_sha256: 51525f638deb40e1dff30a5047abf96f68ba5cede394f15b49f28a5254ac048a
---

# [ContentLoadInterface](Unity.Loading.ContentLoadInterface.md).GetContentFiles

## Declaration

```csharp
public static ContentFile[] GetContentFiles(Unity.Content.ContentNamespace nameSpace);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameSpace | The ContentNamespace used to filter the results. |

### Returns

**ContentFile[]**
Returns an array of all the [ContentFile](Unity.Loading.ContentFile.md)s belonging to the [ContentNamespace](Unity.Content.ContentNamespace.md).

### Description

Returns all the [ContentFile](Unity.Loading.ContentFile.md) handles associated with the provided [ContentNamespace](Unity.Content.ContentNamespace.md).

The results will include all [ContentFile](Unity.Loading.ContentFile.md)s regardless of their [ContentFile.LoadingStatus](Unity.Loading.ContentFile.LoadingStatus.md).

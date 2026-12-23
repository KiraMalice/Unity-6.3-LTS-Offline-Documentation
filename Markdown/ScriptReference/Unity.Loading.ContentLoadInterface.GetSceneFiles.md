---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Loading.ContentLoadInterface.GetSceneFiles.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Loading.ContentLoadInterface.GetSceneFiles.html"
source_sha256: 401ff95eb07e0944d9a4e27931a4933fb69a7ac90babfa2e42e9897299f63039
---

# [ContentLoadInterface](Unity.Loading.ContentLoadInterface.md).GetSceneFiles

## Declaration

```csharp
public static ContentSceneFile[] GetSceneFiles(Unity.Content.ContentNamespace nameSpace);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameSpace | The [ContentNamespace](Unity.Content.ContentNamespace.md) used to filter the results. |

### Returns

**ContentSceneFile[]**
Returns an array of all the [ContentSceneFile](Unity.Loading.ContentSceneFile.md)s belonging to the [ContentNamespace](Unity.Content.ContentNamespace.md).

### Description

An array of all the [ContentSceneFile](Unity.Loading.ContentSceneFile.md)s associated with the [ContentNamespace](Unity.Content.ContentNamespace.md).

The results will include all [ContentFile](Unity.Loading.ContentFile.md)s regardless of their [ContentSceneFile.Status](Unity.Loading.ContentSceneFile.Status.md).

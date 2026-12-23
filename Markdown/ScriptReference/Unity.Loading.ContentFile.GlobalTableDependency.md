---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Loading.ContentFile.GlobalTableDependency.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Loading.ContentFile.GlobalTableDependency.html"
source_sha256: d2a5d02f9a342d36d3ea34b159a903d6c737a908fc9d2cb87f438d7235c879fe
---

# [ContentFile](Unity.Loading.ContentFile.md).GlobalTableDependency

## Declaration

```csharp
public static Unity.Loading.ContentFile GlobalTableDependency;
```

### Description

This [ContentFile](Unity.Loading.ContentFile.md) can be passed as a dependency to [ContentLoadInterface.LoadContentFileAsync](Unity.Loading.ContentLoadInterface.LoadContentFileAsync.md) or [ContentLoadInterface.LoadSceneAsync](Unity.Loading.ContentLoadInterface.LoadSceneAsync.md) to indicate that the external file dependencies should be resolved through the global PersistentManager table. For example, this could be used when the [ContentFile](Unity.Loading.ContentFile.md) references a file loaded through the PersistentManager such as "unity default resources".

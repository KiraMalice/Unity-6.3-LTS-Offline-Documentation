---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Loading.ContentFile.GetObjects.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Loading.ContentFile.GetObjects.html"
source_sha256: c0252f2640bbe4df5ff020a5bbfa7722372b9f4c600577c05d8790da2103e6c5
---

# [ContentFile](Unity.Loading.ContentFile.md).GetObjects

## Declaration

```csharp
public Object[] GetObjects();
```

### Returns

**Object[]**
All the Objects within the [ContentFile](Unity.Loading.ContentFile.md).

### Description

This function can be used to access all the Objects loaded in the [ContentFile](Unity.Loading.ContentFile.md).

This method will raise an exception if when called [ContentFile.LoadingStatus](Unity.Loading.ContentFile.LoadingStatus.md) is not [LoadingStatus.Completed](Unity.Loading.LoadingStatus.Completed.md).

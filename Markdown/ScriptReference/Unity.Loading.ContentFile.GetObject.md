---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Loading.ContentFile.GetObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Loading.ContentFile.GetObject.html"
source_sha256: 178f454eb0bdd89084f41142869983ee27cc0d49829a659d602dfdc0104aa5a4
---

# [ContentFile](Unity.Loading.ContentFile.md).GetObject

## Declaration

```csharp
public Object GetObject(ulong localIdentifierInFile);
```

### Parameters

| Parameter | Description |
| --- | --- |
| lfid | The local file identifier. |

### Returns

**Object**
The loaded Object from the [ContentFile](Unity.Loading.ContentFile.md).

### Description

Used to access objects within the [ContentFile](Unity.Loading.ContentFile.md) by local file identifier.

This method will raise an exception if when called [ContentFile.LoadingStatus](Unity.Loading.ContentFile.LoadingStatus.md) is not [LoadingStatus.Completed](Unity.Loading.LoadingStatus.Completed.md).

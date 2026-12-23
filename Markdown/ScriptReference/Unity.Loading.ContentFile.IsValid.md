---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Loading.ContentFile.IsValid.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Loading.ContentFile.IsValid.html"
source_sha256: 599c15850a7fb34ed561004e327ec146b44f2c3a848d04338af69d3befd5acb7
---

# [ContentFile](Unity.Loading.ContentFile.md).IsValid

## Declaration

```csharp
public bool IsValid;
```

### Description

Returns true if the [ContentFile](Unity.Loading.ContentFile.md) handle is valid.

This will be true immediately after the handle is returned from [ContentLoadInterface.LoadContentFileAsync](Unity.Loading.ContentLoadInterface.LoadContentFileAsync.md). It becomes false after [ContentFile.UnloadAsync](Unity.Loading.ContentFile.UnloadAsync.md) is called.

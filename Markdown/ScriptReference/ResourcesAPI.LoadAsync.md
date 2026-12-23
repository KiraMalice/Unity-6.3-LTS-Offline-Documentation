---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ResourcesAPI.LoadAsync.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ResourcesAPI.LoadAsync.html"
source_sha256: d0b131cf3f74feec96d79b6125169e9a407e3144730fdba6ca04f2c9598efe8d
---

# [ResourcesAPI](ResourcesAPI.md).LoadAsync

## Declaration

```csharp
protected ResourceRequest LoadAsync(string path,
Type systemTypeInstance);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | Path to the target resource to load. |
| systemTypeInstance | Type filter for objects returned. |

### Description

Override for customizing the behavior of the [Resources.LoadAsync](Resources.LoadAsync.md) function.

Note: [AssetBundleRequest](AssetBundleRequest.md) inherits from [ResourceRequest](ResourceRequest.md) and can also be returned here.

---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDeleteResult.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDeleteResult.html"
source_sha256: cfc5b4af2dc5b37a612b7289f3e34a05e1abcf59385d9acbd9e86124e72fb2c7
---

# AssetDeleteResult

enumeration

## Declaration

```csharp

```

### Description

Result of Asset delete operation

### Properties

| Property | Description |
| --- | --- |
| [DidNotDelete](AssetDeleteResult.DidNotDelete.md) | Tells the internal implementation that the callback did not delete the asset. The asset will be delete by the internal implementation. |
| [FailedDelete](AssetDeleteResult.FailedDelete.md) | Tells Unity that the file cannot be deleted and Unity should leave it alone. |
| [DidDelete](AssetDeleteResult.DidDelete.md) | Tells Unity that the asset was deleted by the callback. Unity will not try to delete the asset, but will delete the cached version and preview file. |

---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VideoClipImporter.Equals.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VideoClipImporter.Equals.html"
source_sha256: 502732e03f9f01510e9821c6892b61ea43270080e41d9facbcf06dc9e995272e
---

# [VideoClipImporter](VideoClipImporter.md).Equals

## Declaration

```csharp
public bool Equals(VideoClipImporter rhs);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rhs | The importer to compare with. |

### Returns

**bool**
Returns true if the settings for both VideoClipImporters match. Returns false otherwise.

### Description

Performs a value comparison with another VideoClipImporter.

This method considers objects with identical parameters as being equal. This differs from System.Object.Equals(System.Object) which performs a reference comparison.

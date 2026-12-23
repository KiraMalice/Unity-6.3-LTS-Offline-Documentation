---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchUtils.GetObjectPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchUtils.GetObjectPath.html"
source_sha256: e54314d85221173bc414d4b3ea467fe81fb8a041ef044b70799cb525209b8152
---

# [SearchUtils](Search.SearchUtils.md).GetObjectPath

## Declaration

```csharp
public static string GetObjectPath(Object obj);
```

### Parameters

| Parameter | Description |
| --- | --- |
| obj | Object to obtain a path from. |

### Returns

**string**
Returns the path of an object.

### Description

Get the path of a Unity Object. If it is a GameObject or a Component it is the <see cref="SearchUtils.GetTransformPath(Transform)"/>. Else it is the asset name.

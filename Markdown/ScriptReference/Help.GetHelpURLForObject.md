---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Help.GetHelpURLForObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Help.GetHelpURLForObject.html"
source_sha256: 78962480cccf55f38fb5e806b926cd5461a182e87edcfe2e3c2c8ddf9f4ea50d
---

# [Help](Help.md).GetHelpURLForObject

## Declaration

```csharp
public static string GetHelpURLForObject(Object obj);
```

### Parameters

| Parameter | Description |
| --- | --- |
| obj | The object to retrieve documentation for. |

### Returns

**string**
The documentation URL for the object. Note that this could use the https: or file: schemas.

### Description

Get the URL for this object's documentation.

Additional resources: [Help.HasHelpForObject](Help.HasHelpForObject.md), [Help.ShowHelpForObject](Help.ShowHelpForObject.md).

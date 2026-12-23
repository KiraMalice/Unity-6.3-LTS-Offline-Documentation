---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Content.ContentNamespace.GetOrCreateNamespace.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Content.ContentNamespace.GetOrCreateNamespace.html"
source_sha256: 78f77ee373f5667f1c5709ab65cc88fcc8bedbcde9aa5f5563fe2a090d243509
---

# [ContentNamespace](Unity.Content.ContentNamespace.md).GetOrCreateNamespace

## Declaration

```csharp
public static Unity.Content.ContentNamespace GetOrCreateNamespace(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Name of the ContentNamespace. It must contain only alphanumeric characters and have a maximum length of 16 characters. |

### Returns

**ContentNamespace**
Returns the specified ContentNamespace object.

### Description

Retrieves or creates the ContentNamespace if it doesn't exist.

---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.Hierarchy.GetOrCreatePropertyString.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.Hierarchy.GetOrCreatePropertyString.html"
source_sha256: 6c35f737450d9db6786fda863c3997cab8d6a4b4357ccf52ad7ca4aa35f0d7a5
---

# [Hierarchy](Unity.Hierarchy.Hierarchy.md).GetOrCreatePropertyString

## Declaration

```csharp
public Unity.Hierarchy.HierarchyPropertyString GetOrCreatePropertyString(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The property name. |

### Returns

**HierarchyPropertyString**
The property accessor.

### Description

Creates a string property with a specified name.

The result of this method should be stored and reused to avoid the costly lookup by name.
